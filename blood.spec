%global debug_package %{nil}
# std-store libs cannot be stripped
%global __strip /bin/true

%bcond boot 0
%global bootver %{version}

Name:           blood
Version:        0.0.26
Release:        1%{?dist}
Summary:        A stupidly fast language for building anything

License:        MIT
URL:            https://blood-lang.org/
Source0:        https://github.com/anomalyco/blood/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
%if %{with boot}
Source1:        https://github.com/anomalyco/blood/releases/download/v%{bootver}/blood-%{bootver}-linux-x86_64.tar.gz
Source2:        https://github.com/anomalyco/blood/releases/download/v%{bootver}/blood-%{bootver}-linux-arm64.tar.gz
%endif

%if %{without boot}
BuildRequires:  blood
%endif
BuildRequires:  clang
Requires:       clang

%description
Blood is a systems programming language.
It compiles to native code and WebAssembly.


%prep
%autosetup -n blood-%{version}

%if %{with boot}
mkdir boot
%ifarch x86_64
tar -xf %{SOURCE1} -C boot
%endif
%ifarch aarch64
tar -xf %{SOURCE2} -C boot
%endif
%endif


%build
%if %{with boot}
OLDPATH=$PATH
PATH=${PWD}/boot:$PATH
%endif
time blood build
%if %{with boot}
PATH=$OLDPATH
%endif
mv drive blood
time ./blood build --std-store std-store


%install
%global blooddir %{_libdir}/blood
mkdir -p %{buildroot}%{blooddir}/share
cp -pr blood std-store %{buildroot}%{blooddir}
cp -pr releases/migrations %{buildroot}%{blooddir}/share

mkdir %{buildroot}%{_bindir}
ln -s ../%{_lib}/blood/blood %{buildroot}%{_bindir}


%files
%license LICENSE THIRD-PARTY-NOTICES.md UNICODE-LICENSE.txt
%doc README.md docs releases
%{_bindir}/blood
%{blooddir}


%changelog
* Tue Dec 29 2026 Jens Petersen <petersen@redhat.com> - 0.0.26-1
- https://github.com/anomalyco/blood/releases/tag/v0.0.26

* Sun Dec 27 2026 Jens Petersen <petersen@redhat.com> - 0.0.25-1
- https://github.com/anomalyco/blood/releases/tag/v0.0.25

* Sun Dec 27 2026 Jens Petersen <petersen@redhat.com> - 0.0.24-1
- https://github.com/anomalyco/blood/releases/tag/v0.0.24

* Fri Dec 25 2026 Jens Petersen <petersen@redhat.com> - 0.0.23-0.2
- rebuild without bootstrap

* Fri Dec 25 2026 Jens Petersen <petersen@redhat.com> - 0.0.23-0.1
- https://github.com/anomalyco/blood/releases/tag/v0.0.23

* Fri Dec 25 2026 Jens Petersen <petersen@redhat.com> - 0.0.22
- bootstrap from upstream binary tarballs
