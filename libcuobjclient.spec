%global debug_package %{nil}
%global __strip /bin/true
%global _missing_build_ids_terminate_build 0
%global _build_id_links none
%global major_package_version 13-1

Name:           libcuobjclient
Epoch:          1
Version:        1.4.0.109
Release:        1%{?dist}
Summary:        NVIDIA CUDA cuObject Client
License:        CUDA Toolkit
URL:            https://developer.nvidia.com/cuda-toolkit
ExclusiveArch:  x86_64 aarch64

Source0:        https://developer.download.nvidia.com/compute/cuda/redist/%{name}/linux-x86_64/%{name}-linux-x86_64-%{version}-archive.tar.xz
Source1:        https://developer.download.nvidia.com/compute/cuda/redist/%{name}/linux-sbsa/%{name}-linux-sbsa-%{version}-archive.tar.xz
Source3:        cuobjclient.pc

Conflicts:      %{name}-%{major_package_version} < %{?epoch:%{epoch}:}%{version}-%{release}

%description
asd

%package devel
Summary:        Development files for NVIDIA CUDA cuObject Client
Requires:       %{name}%{_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Conflicts:      %{name}-devel-%{major_package_version} < %{?epoch:%{epoch}:}%{version}

%description devel
RDMA Acceleration for S3-Compatible Object Storage.

%prep
%ifarch x86_64
%setup -q -n %{name}-linux-x86_64-%{version}-archive
%endif

%ifarch aarch64
%setup -q -T -b 1 -n %{name}-linux-sbsa-%{version}-archive
%endif

%install
mkdir -p %{buildroot}%{_includedir}
mkdir -p %{buildroot}%{_libdir}
mkdir -p %{buildroot}%{_libdir}/pkgconfig/
mkdir -p %{buildroot}%{_sysconfdir}

cp -fr include/* %{buildroot}%{_includedir}/
cp -fr lib/lib* %{buildroot}%{_libdir}/
cp -fr %{SOURCE3} %{buildroot}/%{_libdir}/pkgconfig/
cp -fr etc/* %{buildroot}%{_sysconfdir}/

# Set proper variables
sed -i \
    -e 's|CUDA_VERSION|%{version}|g' \
    -e 's|LIBDIR|%{_libdir}|g' \
    -e 's|INCLUDE_DIR|%{_includedir}|g' \
    %{buildroot}/%{_libdir}/pkgconfig/*.pc

%files
%license LICENSE
%config(noreplace) %{_sysconfdir}/cuobj.json
%{_libdir}/libcuobjclient.so.*

%files devel
%doc README cuObjRDMADESCRprotocolformat.pdf
%{_includedir}/cuobjclient.h
%{_includedir}/cuobjextrc_types.h
%{_includedir}/cuobjtelem.h
%{_libdir}/libcuobjclient.so
%{_libdir}/pkgconfig/cuobjclient.pc

%changelog
* Fri Dec 11 2026 Simone Caronni <negativo17@gmail.com> - 1:1.4.0.109-1
- Update to 1.4.0.109.

* Sat Nov 28 2026 Simone Caronni <negativo17@gmail.com> - 1:1.4.0.107-1
- Update to 1.4.0.107.
- Add default configuration file.

* Tue Sep 29 2026 Simone Caronni <negativo17@gmail.com> - 1:1.3.0.109-1
- Update to 1.3.0.109.

* Fri Aug 07 2026 Simone Caronni <negativo17@gmail.com> - 1:1.2.0.68-1
- Update to 1.2.0.68.

* Thu Mar 19 2026 Simone Caronni <negativo17@gmail.com> - 1:1.1.0.44-1
- Update to 1.1.0.44.

* Mon Feb 02 2026 Simone Caronni <negativo17@gmail.com> - 1:1.0.0.26-1
- First build.
