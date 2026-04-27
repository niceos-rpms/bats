Name:           bats
Version:        1.13.0
Release:        1%{?dist}
BuildArch:      noarch

Summary:        Bats is a Bash testing framework
Summary(ru):    Bats — фреймворк для тестирования Bash-скриптов

License:        MIT
URL:            https://github.com/bats-core/bats-core
Source0:        %{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  parallel
BuildRequires:  procps-ng

Requires:       bash
Requires:       parallel

%description
Bats (Bash Automated Testing System) is a testing framework for Bash. It allows
you to write automated tests for command-line programs and shell scripts, with
a simple, readable syntax and support for setup/teardown and assertions.

%description -l ru
Bats (Bash Automated Testing System) — тестовый фреймворк для Bash, предназначенный
для написания и запуска автоматических тестов для сценариев командной строки и
скриптов. Поддерживает удобный синтаксис, setup/teardown и проверки результатов
выполнения команд.

%prep
%autosetup -n bats-core-%{version}

%install
./install.sh %{buildroot}%{_prefix}

%check
./bin/bats test

%files
%defattr(-,root,root)
%license LICENSE.md
%doc AUTHORS README.md docs/CHANGELOG.md
%{_bindir}/%{name}
%{_libexecdir}/%{name}-core
%{_prefix}/lib/%{name}-core
%{_mandir}/man1/%{name}.1.gz
%{_mandir}/man7/%{name}.7.gz

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.13.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
