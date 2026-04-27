%bcond_with     bootstrap

Name:           linuxquota
Version:        4.11
Release:        1%{?dist}
Summary:        Utilities for managing quotas on file systems
Summary(ru):    Утилиты для управления квотами на файловых системах
License:        GPL-2.0-only
URL:            https://sourceforge.net/projects/linuxquota/
Source0:        https://downloads.sourceforge.net/project/linuxquota/quota-tools/4.11/quota-4.11.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make

Requires:       glibc

%description
linuxquota provides utilities for managing disk quotas on Linux file systems. It
allows administrators to set limits for user and group disk usage and to monitor
and control resource consumption.

%description -l ru
linuxquota — утилиты для управления квотами дискового пространства в системах на
базе Linux. Они позволяют администраторам устанавливать ограничения на
использование дискового пространства для пользователей и групп, а также
отслеживать и контролировать использование ресурсов.

%prep
%setup -q -n quota-%{version}

%build
%configure
%make_build

%install
rm -rf %{buildroot}
%make_install

%files
%defattr(-,root,root,-)
%license COPYING
%doc README.mailserver README.ldap-support
%{_sbindir}/*
%{_bindir}/*
/etc/*
%{_mandir}/man*/*
/usr/share/locale/*/LC_MESSAGES/*
/usr/share/doc/quota/*
%if %{with bootstrap}
/usr/include/rpcsvc/*
%endif

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 4.11-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
