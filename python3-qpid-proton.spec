%global proton_datadir %{_datadir}/proton
%global proton_licensedir %{_licensedir}/proton

Name:           python3-qpid-proton
Version:        0.41.1
Release:        3%{?dist}
Summary:        Python package for the Qpid Proton messaging library
License:        Apache-2.0
URL:            https://qpid.apache.org/proton/

Source0:        qpid-proton-%{version}.tar.gz
Patch0:         proton.patch

BuildRequires: cmake
BuildRequires: gcc
BuildRequires: pkgconfig(libqpid-proton) = %{version}
BuildRequires: python3-devel
BuildRequires: python3-cffi
BuildRequires: python3-pip
BuildRequires: python3-setuptools
BuildRequires: python3-build
BuildRequires: python3-wheel
BuildRequires: python3-sphinx

Requires: qpid-proton-c%{?_isa} = %{version}
Requires: python3-cffi
%py_provides python3-proton

%description
Python language bindings for the Qpid Proton messaging library.

%package docs
Summary:   Documentation for the Python language bindings for Qpid Proton
BuildArch: noarch

%description docs
%{summary}.

%files docs
%license %{proton_licensedir}/LICENSE.txt
%doc %{proton_datadir}/docs/api-py
%doc %{proton_datadir}/examples/python

%prep
%autosetup -C -p1

%conf
%cmake  \
    -DBUILD_EXAMPLES=NO \
    -DENABLE_FUZZ_TESTING=NO \
    -DENABLE_PYTHON_ISOLATED=NO \
    -DBUILD_PYTHON_UNBUNDLED_PKG=ON

%build
%cmake_build --target pypkg_src_copied
QPID_PYTHON_UNBUNDLING=unbundled
export QPID_PYTHON_UNBUNDLING
%pyproject_wheel -d %{_vpath_builddir}/python 

%cmake_build --target pytest_cffi
%cmake_build --target docs


%install
%pyproject_install
%pyproject_save_files proton cproton*

# Install LICENSE, API docs and examples
install -dm 755 %{buildroot}%{proton_licensedir}
install -pm 644 LICENSE.txt %{buildroot}%{proton_licensedir}
%cmake_install --component Python
%cmake_install --component documentation

%check
%pyproject_check_import -e proton.tracing

%files -f %{pyproject_files}

%changelog
* Wed Nov 25 2026 Andrew Stitcher <astitcher@apache.org> - 0.41.1-3
- First build of seperated python3-qpid-proton for Fedora
