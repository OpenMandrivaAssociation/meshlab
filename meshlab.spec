%define oname MeshLab
%define name %(echo %oname | tr [:upper:] [:lower:])

%define bundled_libE57Format_version	3.2.0
%define bundled_libigl_version		2.6.0
%define bundled_OpenCTM_version	1.0.3
%define bundled_StructureSynth_version	1.5.1
%define bundled_tinygltf_version	2.9.6
%define bundled_u3d_version		1.5.1
%define bundled_lib3mf_version		2.4.1
%define bundled_corto_version		2025.07
%define bundled_nexus_version		2025.05

%bcond_without	system_e57
%bcond_without	system_levmar

Summary:	An open source system for processing and editing 3D triangular meshes
Name:	meshlab
Version:	2025.07
Release:	3
Group:	Graphics
# Bundled e57 is Boost-licensed
# bundled glew is BSD-3-Clause
# bundled picojson is BSD-2-Clause-Patent
License:	GPLv2+ and BSD-2-Clause-Patent and BSD-3-Clause and Public Domain and ASL 2.0 and BSL-1.0
Url:	https://github.com/cnr-isti-vclab/meshlab
Source0:	https://github.com/cnr-isti-vclab/meshlab/archive/%{oname}-%{version}/%{name}-%{oname}-%{version}.tar.gz
Source100:	%{name}.rpmlintrc
# FIXME: actually can't be build as a indipendent library
Source1:	https://github.com/cnr-isti-vclab/vcglib/archive/%{version}/vcglib-%{version}.tar.gz
# External projects are no more bundled into the archive
#   libE57Format
Source10:	https://github.com/asmaloney/libE57Format/archive/refs/tags/v%{bundled_libE57Format_version}/libE57Format-%{bundled_libE57Format_version}.tar.gz
#   libigl
#   FIXME: consider packaging it separately
Source11:	https://github.com/libigl/libigl/archive/refs/tags/v%{bundled_libigl_version}/libigl-%{bundled_libigl_version}.tar.gz
#   nexsus
#   FIXME: consider packaging it separately
Source12:	https://www.meshlab.net/data/libs/nexus-%{bundled_nexus_version}.zip
#   corto
#   FIXME: consider packaging it separately
Source13:	https://www.meshlab.net/data/libs/corto-%{bundled_corto_version}.zip
#   nexsus
#   FIXME: consider packaging it separately (but no more mantained)
Source14:	https://www.meshlab.net/data/libs/OpenCTM-%{bundled_OpenCTM_version}-src.zip
#   Meshlab's fork of StructureSynth
Source15:	https://github.com/alemuntoni/StructureSynth/archive/refs/tags/%{bundled_StructureSynth_version}/StructureSynth-%{bundled_StructureSynth_version}.zip
#   tinygltf 
#   FIXME: meshlab requirees an old version
Source16:	https://github.com/syoyo/tinygltf/archive/refs/tags/v%{bundled_tinygltf_version}/tinygltf-%{bundled_tinygltf_version}.tar.gz
#   u3d
#   FIXME: consider packaging it separately
Source17:	https://www.meshlab.net/data/libs/u3d-%{bundled_u3d_version}.zip
#  lib3mf
#   FIXME: consider packaging it separately
Source18:	https://github.com/3MFConsortium/lib3mf/releases/download/v2.4.1/lib3mf-%{bundled_lib3mf_version}-source-with-submodules.zip

Patch0:		meshlab-2025.07-fix-cmake-install-path.patch
Patch1:		meshlab-2025.07-fix-cmake-minimum-version.patch
Patch2:	meshlab-2025.07-use-system-e57format.patch
Patch3:	meshlab-2025.07-use-system-levmar.patch
Patch4:	meshlab-2025.07-add-missing-include.patch
Patch5:	meshlab-2025.07-update-bundled-sources-versions.patch
BuildRequires:	cmake >= 3.18
BuildRequires:	imagemagick
BuildRequires:	ninja
BuildRequires:	atomic-devel
BuildRequires:	boost-devel
BuildRequires:	embree-devel
BuildRequires:	gomp-devel
BuildRequires:	qt5-qtbase-devel
BuildRequires:	cmake(cgal)
%if %{with system_e57}
BuildRequires:	cmake(e57format)
%endif
BuildRequires:	cmake(qhull)
BuildRequires:	pkgconfig(bzip2)
BuildRequires:	pkgconfig(eigen3)
BuildRequires:	pkgconfig(glew)
BuildRequires: pkgconfig(glu)
BuildRequires: pkgconfig(gmp)
BuildRequires: pkgconfig(gmpxx)
BuildRequires:	pkgconfig(levmar)
BuildRequires:	pkgconfig(lib3ds)
BuildRequires:	pkgconfig(libexif)
BuildRequires:	pkgconfig(muparser)
BuildRequires:	pkgconfig(mpfr)
BuildRequires:	pkgconfig(Qt5Core)
BuildRequires:	pkgconfig(Qt5Gui)
BuildRequires:	pkgconfig(Qt5OpenGL)
BuildRequires:	pkgconfig(Qt5Network)
BuildRequires:	pkgconfig(Qt5Widgets)
BuildRequires:	pkgconfig(Qt5Xml)
BuildRequires:	pkgconfig(tbb)
BuildRequires:	pkgconfig(xerces-c)
BuildRequires:	pkgconfig(zlib)

%description
MeshLab is an open source, portable, and extensible system for the processing
and editing of unstructured large 3D triangular meshes. It is aimed to help
the processing of the typical not-so-small unstructured models arising in 3D
scanning, providing a set of tools for editing, cleaning, healing, inspecting,
rendering and converting this kind of meshes.

MeshLab is mostly based on the open source C++ mesh processing library VCGlib
developed at the Visual Computing Lab of ISTI - CNR. VCG can be used as a
stand-alone large-scale automated mesh processing pipeline, while MeshLab
makes it easy to experiment with its algorithms interactively.

%files
%license LICENSE.txt
%license src/external/downloads/u3d-*/COPYING
%license resources/shaders/3Dlabs-license.txt
%license resources/shaders/LightworkDesign-license.txt
%doc README.md
%doc docs/readme.txt
%doc docs/privacy.txt
%{_bindir}/%{name}*
%{_libdir}/*.so*
%{_libdir}/%{name}/
%{_datadir}/%{name}/
%{_datadir}/applications/%{name}.desktop
%{_iconsdir}/hicolor/*/apps/%{name}.png
%{_datadir}/pixmaps/%{name}.xpm

#---------------------------------------------------------------------------

%prep
%setup -q -n %{name}-%{oname}-%{version} -a 1
%patch -P 0 -p1 -b .libdirfix
%patch -P 1 -p1 -b .cmake
%if %{with system_e57}
%patch -P 2 -p1 -b .system-e57
%endif
%if %{with system_levmar}
%patch -P 3 -p1 -b .system-levmar
%endif

# Use vcglib from our sources
rm -fr src/vcglib
mv vcglib-%{version} src/vcglib

# Fix plugin path
sed -i -e 's|"lib"|"%{_lib}"|g' src/common/globals.cpp

# Add external sources
pushd src/external
	mkdir -p downloads
	cd downloads
	%if !%{with system_e57}
	tar xzvf %{SOURCE10}
	%endif
	tar xzvf %{SOURCE11}
	unzip %{SOURCE12}
	unzip %{SOURCE14}
	unzip %{SOURCE15}
	tar xzvf %{SOURCE16}
	unzip %{SOURCE17}
	mkdir lib3mf-%{bundled_lib3mf_version}
	pushd lib3mf-%{bundled_lib3mf_version}
		unzip %{SOURCE18}
	popd
	pushd nexus-%{bundled_nexus_version}/src
		rm -rf corto
		unzip %{SOURCE13}
		mv corto-%{bundled_corto_version} corto
	popd
popd

# These patches need to apply after we made the bundled source tree
pushd src/external/downloads
	%patch -P 4 -p1 -b .3mf
popd
%patch -P 5 -p1 -b .versions

%if 0
# Remove some other bundles
rm -rf src/external/glew*
rm -rf src/external/qhull*
rm -rf src/external/lib3ds*
rm -rf src/external/muparser*
%endif

# Fix Plugin path
sed -i -e 's|"lib"|"%{_lib}"|g' src/common/globals.cpp


%build
# With clang the build fails
export CC=gcc
export CXX=g++
%global cpp_std c++17
export CXXFLAGS="%{optflags} -fopenmp -DSYSTEM_QHULL -I/usr/include/libqhull"
export CMAKE_BUILD_DIR=src/build

#global _vpath_srcdir src
%cmake -Wno-dev \
	-DMESHLAB_USE_DEFAULT_BUILD_AND_INSTALL_DIRS:BOOL=ON \
	-DCMAKE_SKIP_RPATH:PATH=ON \
	-DCMAKE_VERBOSE_MAKEFILE:BOOL=OFF \
	-DCMAKE_BUILD_TYPE=RelWithDebInfo \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_BOOST:BOOL=OFF \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_CGAL:BOOL=OFF \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_LIBE57:BOOL=%{?!with_system_e57:ON}%{?with_system_e57:OFF} \
	-DMESHLAB_ALLOW_SYSTEM_LIBE57_FORMAT:BOOL=%{?with_system_e57:ON}%{?!with_system_e57:OFF} \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_EMBREE:BOOL=ON \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_LEVMAR:BOOL=OFF \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_LIB3DS:BOOL=OFF \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_LIB3MF:BOOL=OFF \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_LIBIGL:BOOL=ON \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_MUPARSER:BOOL=OFF \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_NEXUS:BOOL=ON \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_OPENCTM:BOOL=ON \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_STRUCTURE_SYNTH:BOOL=ON \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_TINYGLTF:BOOL=ON \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_U3D:BOOL=ON \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_XERCES:BOOL=OFF \
	-DMESHLAB_ALLOW_DOWNLOAD_SOURCE_QHULL:BOOL=OFF \
	-DMESHLAB_ALLOW_BUNDLED_SOURCE_EASYEXIF:BOOL=ON \
	-DMESHLAB_ALLOW_BUNDLED_SOURCE_GLEW:BOOL=OFF \
	-DMESHLAB_ALLOW_BUNDLED_NEWUOA:BOOL=ON \
	-DMESHLAB_ALLOW_SYSTEM_BOOST:BOOL=ON \
	-DMESHLAB_ALLOW_SYSTEM_CGAL:BOOL=ON \
	-DMESHLAB_ALLOW_SYSTEM_EMBREE:BOOL=ON \
	-DMESHLAB_ALLOW_SYSTEM_GLEW:BOOL=ON \
	-DMESHLAB_ALLOW_SYSTEM_LIB3DS_BOOL=ON \
	-DMESHLAB_ALLOW_SYSTEM_MUPARSER:BOOL=ON \
	-DMESHLAB_ALLOW_SYSTEM_OPENCTM:BOOL=ON \
	-DMESHLAB_ALLOW_SYSTEM_QHULL:BOOL=ON \
	-DMESHLAB_ALLOW_SYSTEM_XERCES:BOOL=ON \
	-DEigen3_DIR=%{_includedir}/eigen3 \
	-DQhull_DIR=%{_includedir}/libqhull \
	-G Ninja
%ninja_build


%install
%ninja_install -C src/build

# Drop unwanted static lib
rm -f %{buildroot}%{_libdir}/libIDTF.a

# Install more icons
for d in 16 32 48 64 72 128 256
do
	install -dm 0755 %{buildroot}%{_iconsdir}/hicolor/${d}x${d}/apps/
	convert -background none -size "${d}x${d}" %{name}.png \
			%{buildroot}%{_iconsdir}/hicolor/${d}x${d}/apps/%{name}.png
done
install -dm 0755 %{buildroot}%{_datadir}/pixmaps/
convert -background none -size "64x64"  %{name}.png \
			%{buildroot}%{_datadir}/pixmaps/%{name}.xpm

# Provide a launcher script
mv %{buildroot}%{_bindir}/%{name} %{buildroot}%{_bindir}/%{name}-bin
cat > %{buildroot}%{_bindir}/%{name} <<EOF
#!/bin/sh
QT_QPA_PLATFORM=xcb LD_LIBRARY_PATH=/usr/lib64/meshlab:\$LD_LIBRARY_PATH %{name}-bin
EOF
chmod 0755 %{buildroot}%{_bindir}/%{name}

