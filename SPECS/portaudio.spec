%bcond_with     bootstrap

Name:           portaudio
Version:        19.7.0
Release:        1%{?dist}
Summary:        Cross-platform open-source audio I/O library
Summary(ru):    Кроссплатформенная библиотека аудио I/O с открытым исходным кодом
License:        MIT
URL:            http://www.portaudio.com/
Source0:        https://github.com/PortAudio/portaudio/archive/v%{version}/%{name}-%{version}.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/portaudio/raw/rawhide/f/portaudio-pkgconfig-alsa.patch
Patch1:         https://src.fedoraproject.org/rpms/portaudio/raw/rawhide/f/portaudio-audacity.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  alsa-lib-devel
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  doxygen
BuildRequires:  gcc
BuildRequires:  gcc-c++
# BuildRequires:  jack-audio-connection-kit-devel
BuildRequires:  libtool
BuildRequires:  make

%description
PortAudio is a portable audio I/O library designed for cross-platform support
of audio. It uses a callback mechanism to request audio processing. Audio can
be generated in various formats, including 32-bit floating point, and will be
converted to the native format internally.

%description -l ru
PortAudio — переносимая библиотека аудио I/O для кроссплатформенной поддержки
работы со звуком. Использует callback-механизм для запроса обработки аудио.
Звук может генерироваться в разных форматах, включая 32-битный float, и
внутренне будет приведён к нативному формату.

%package devel
Summary:        Development files for portaudio
Summary(ru):    Файлы разработки для portaudio
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
This package contains files required to build applications that use the
portaudio library.

%description -l ru -n %{name}-devel
Пакет содержит файлы, необходимые для сборки приложений, использующих библиотеку portaudio.

%prep
%setup -q -n %{name}-%{version}
%patch0 -p1
%patch1 -p1

# RU: Перегенерация autotools-файлов.
# EN: Regenerate autotools files.
autoreconf -fiv
cd bindings/cpp && autoreconf -fi

%build
%configure --disable-static --enable-cxx

# RU: Удаление rpath-логики из libtool для C++ биндингов.
# EN: Remove rpath logic from libtool for C++ bindings.
sed -i 's|^hardcode_libdir_flag_spec=.*|hardcode_libdir_flag_spec=""|g' bindings/cpp/libtool
sed -i 's|^runpath_var=LD_RUN_PATH|runpath_var=DIE_RPATH_DIE|g' bindings/cpp/libtool

# RU: Сборка без параллелизма (у апстрима есть проблемы с -j).
# EN: Build without parallelism (upstream has issues with -j).
make

# RU: Генерация HTML-документации.
# EN: Generate HTML documentation.
doxygen

%install
%make_install

find %{buildroot} -type f -name '*.la' -delete
find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%{_fixperms} -c %{buildroot}

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE.txt
%doc README.md
%{_libdir}/libportaudio.so.2*
%{_libdir}/libportaudiocpp.so.0*

%files devel
%doc doc/html/*
%{_includedir}/portaudiocpp
%{_includedir}/portaudio.h
%if %{with bootstrap}
%{_includedir}/pa_jack.h
%endif
%{_includedir}/pa_linux_alsa.h
%{_includedir}/pa_unix_oss.h
%{_libdir}/libportaudio.so
%{_libdir}/libportaudiocpp.so
%{_libdir}/pkgconfig/portaudio-2.0.pc
%{_libdir}/pkgconfig/portaudiocpp.pc

%changelog
* Thu Jan 29 2026 NiceOS Team <niceos@ncsgp.ru> - 19.7.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
