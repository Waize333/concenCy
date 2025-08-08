#!/bin/bash

# Concen-cy Debian Package Builder - Streamlit Version
# This script creates a .deb package for the Streamlit app

set -e  # Exit on any error

APP_NAME="concen-cy"
VERSION="1.0.0"
ARCH="amd64"
MAINTAINER="Concen-cy Team <contact@concen-cy.app>"
DESCRIPTION_SHORT="A modern focus timer web application"
DESCRIPTION_LONG="Concen-cy helps you maintain productivity using the Pomodoro Technique with customizable work and break intervals. Features include session tracking and a modern web interface."

echo "🔨 Building Concen-cy .deb package (Streamlit version)..."

# Clean previous builds
echo "🧹 Cleaning previous builds..."
rm -rf ${APP_NAME}-deb/ *.deb

# Create Debian package structure
echo "📁 Creating Debian package structure..."
DEB_DIR="${APP_NAME}-deb"
mkdir -p ${DEB_DIR}/DEBIAN
mkdir -p ${DEB_DIR}/opt/${APP_NAME}
mkdir -p ${DEB_DIR}/usr/share/applications
mkdir -p ${DEB_DIR}/usr/share/pixmaps
mkdir -p ${DEB_DIR}/usr/local/bin

# Copy application files
echo "📋 Copying application files..."
cp app.py ${DEB_DIR}/opt/${APP_NAME}/
cp requirements.txt ${DEB_DIR}/opt/${APP_NAME}/ 2>/dev/null || echo "streamlit>=1.28.0" > ${DEB_DIR}/opt/${APP_NAME}/requirements.txt

# Copy icon if exists
if [ -f "icon.png" ]; then
    cp icon.png ${DEB_DIR}/usr/share/pixmaps/${APP_NAME}.png
fi

# Create launcher script
cat > ${DEB_DIR}/opt/${APP_NAME}/launch.sh << 'EOF'
#!/bin/bash
cd /opt/concen-cy
export STREAMLIT_SERVER_HEADLESS=true
export STREAMLIT_SERVER_PORT=8501
export STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

# Start Streamlit and open browser
streamlit run app.py --server.headless=true --browser.serverAddress=localhost --browser.gatherUsageStats=false &
sleep 3
xdg-open http://localhost:8501
EOF

chmod +x ${DEB_DIR}/opt/${APP_NAME}/launch.sh

# Create desktop entry
echo "🖥️  Creating desktop entry..."
cat > ${DEB_DIR}/usr/share/applications/${APP_NAME}.desktop << EOF
[Desktop Entry]
Name=ConcenCy
Comment=${DESCRIPTION_SHORT}
Exec=/opt/${APP_NAME}/launch.sh
Icon=${APP_NAME}
Terminal=false
Type=Application
Categories=Productivity;Office;Utility;
StartupNotify=true
Keywords=timer;focus;productivity;pomodoro;
EOF

# Create command line launcher
cat > ${DEB_DIR}/usr/local/bin/${APP_NAME} << 'EOF'
#!/bin/bash
cd /opt/concen-cy
streamlit run app.py
EOF
chmod +x ${DEB_DIR}/usr/local/bin/${APP_NAME}

# Create control file
echo "📝 Creating control file..."
cat > ${DEB_DIR}/DEBIAN/control << EOF
Package: ${APP_NAME}
Version: ${VERSION}
Section: productivity
Priority: optional
Architecture: ${ARCH}
Depends: python3, python3-pip, xdg-utils
Maintainer: ${MAINTAINER}
Description: ${DESCRIPTION_SHORT}
 ${DESCRIPTION_LONG}
 .
 Features:
 * Web-based interface accessible from any browser
 * Customizable work and break timers
 * Session tracking and statistics
 * Light and dark themes
 * Auto-start next cycle option
 * Modern, responsive design
Homepage: https://github.com/yourusername/concen-cy
EOF

# Create postinst script
echo "⚙️  Creating post-installation script..."
cat > ${DEB_DIR}/DEBIAN/postinst << 'EOF'
#!/bin/bash
set -e

# Install Python dependencies
echo "Installing Python dependencies..."
pip3 install -r /opt/concen-cy/requirements.txt

# Update desktop database
if [ -x /usr/bin/update-desktop-database ]; then
    update-desktop-database /usr/share/applications
fi

# Update icon cache
if [ -x /usr/bin/gtk-update-icon-cache ]; then
    gtk-update-icon-cache -f -t /usr/share/pixmaps 2>/dev/null || true
fi

echo ""
echo "🎉 ConcenCy installed successfully!"
echo ""
echo "📍 You can find it in your applications menu under 'Productivity'"
echo "📍 Or run 'concen-cy' from the terminal"
echo "📍 The app will open in your default web browser"
echo ""
echo "🌐 Access URL: http://localhost:8501"

exit 0
EOF

# Create prerm and postrm scripts
cat > ${DEB_DIR}/DEBIAN/prerm << 'EOF'
#!/bin/bash
set -e

# Stop any running Streamlit instances
pkill -f "streamlit run.*app.py" 2>/dev/null || true

exit 0
EOF

cat > ${DEB_DIR}/DEBIAN/postrm << 'EOF'
#!/bin/bash
set -e

case "$1" in
    remove|purge)
        # Update desktop database
        if [ -x /usr/bin/update-desktop-database ]; then
            update-desktop-database /usr/share/applications
        fi
        
        # Update icon cache
        if [ -x /usr/bin/gtk-update-icon-cache ]; then
            gtk-update-icon-cache -f -t /usr/share/pixmaps 2>/dev/null || true
        fi
        ;;
esac

exit 0
EOF

# Make scripts executable
chmod 755 ${DEB_DIR}/DEBIAN/postinst
chmod 755 ${DEB_DIR}/DEBIAN/prerm
chmod 755 ${DEB_DIR}/DEBIAN/postrm

# Calculate installed size
INSTALLED_SIZE=$(du -sk ${DEB_DIR} | cut -f1)
echo "Installed-Size: ${INSTALLED_SIZE}" >> ${DEB_DIR}/DEBIAN/control

# Build the .deb package
echo "📦 Building .deb package..."
DEB_FILE="${APP_NAME}_${VERSION}_${ARCH}.deb"

dpkg-deb --build ${DEB_DIR} ${DEB_FILE}

# Clean up
rm -rf ${DEB_DIR}

echo ""
echo "🎉 Success! Package created: ${DEB_FILE}"
echo ""
echo "📥 To install: sudo dpkg -i ${DEB_FILE}"
echo "🗑️  To uninstall: sudo apt-get remove ${APP_NAME}"
echo ""
echo "✅ Your .deb package is ready!"
