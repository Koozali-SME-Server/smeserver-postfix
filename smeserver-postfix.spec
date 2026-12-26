%define name smeserver-postfix
%define version 1.0
%define release 34
Summary: This is what smeserver-postfix does.
Name: %{name}
Version: %{version}
Release: %{release}%{?dist}
Source: %{name}-%{version}.tar.gz
License: GNU GPL version 2
Group: SMEserver/addon
BuildRoot: %{_tmppath}/%{name}-buildroot
Prefix: %{_prefix}
BuildArchitectures: noarch
BuildRequires: e-smith-devtools
Requires: e-smith-release >= 10.0
Requires: postfix 
Requires: postfix-perl-scripts
Requires: postfix-pcre
Requires: zsh
Requires: smeserver-mini-qmail
AutoReqProv: no

%description
Koozali SME Server wrapper to configure postfix

%changelog
* Sat Dec 26 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-34.sme
- fix MaxMessageSize migration [SME: 13933]

* Sun Dec 13 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-33.sme
- inet_protocols = ipv4 [SME: 13906]

* Sat Dec 12 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-32.sme
- fix SMTPSmartHost migration [SME: 13910]
  better handling of peerport in main and sasl_passwd

* Sun Jun 14 2026 Brian Read <brianr@koozali.org> 1.0-31.sme
- Fix syntax errors in main.cf [SME: 13600]

* Tue Apr 14 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-30.sme
- better handling of extensions with postqmail-local [SME: 13469]

* Thu Feb 26 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-29.sme
- populate relay_domains if DelegatedMailserver/MailServer defined [SME: 13430]

* Sun Feb 15 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-28.sme
- fix virtual_extensions.pcre user regex [SME: 13435]

* Fri Feb 13 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-27.sme
- populate relay_domains if DelegatedMailserver/MailServer defined [SME: 13430]
- reuse EmailTo as catch all for a domain [SME: 13436]
  remove VirtualMail 

* Mon Feb 09 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-26.sme
- fix temporary failure for groups with hyphen [SME: 13414]

* Sat Feb 07 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-25.sme
- fix outgoing emails being filtered by virtual_extensions.pcre [SME: 13414]
- fix email pseudonym to email pseudonym fails [SME: 10440]

* Thu Jan 29 2026 Brian Read <brianr@koozali.org> 1.0-23.sme
- fix typo in transport file fragment [SME: 13412]

* Thu Jan 29 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-22.sme
- add transport_map unconditionnaly [SME: 13407]

* Tue Jan 27 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-21.sme
- reject email to ibays [SME: 13407]
- reload postfix for ibays events

* Mon Jan 26 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-19.sme
- fix MaxMessageSize cannot exceed mailbox_size_limit [SME: 13399]
- add expand-template for delimiter [SME: 13263 ]

* Sat Jan 24 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-18.sme
- fix smtp auth on port 465 requires extra settings [SME: 13406]
- reject email to ibays [SME: 13407]
- workaround recipient delimiter [SME: 13263 ]
- remove users from /etc/aliases [SME: 13262]

* Sat Nov 29 2025 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-17.sme
- remove smtp-auth-proxy refrence [SME: 13286]

* Tue Nov 18 2025 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-16.sme
- set default CA root file [SME: 13312]

* Wed Nov 12 2025 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-15.sme
- make myorigine more unique [SME: 13284]
  to avoid a pseudonym matching it and triggering do not list domain 
  in BOTH mydestination and virtual_alias_domains
- added support for qpsmtpd{Helohost} as myhostname
- migrate SMTPSmartHost and smtp-auth-proxy to postfix [SME: 13286]

* Sun Nov 09 2025 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-13.sme
- expand the template and rebuild db file  [SME: 13262]

* Sun Nov 02 2025 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-12.sme
- template /etc/aliases [SME: 13262]
- implement postfix delayed delivery notifications [SME: 12854]

* Wed Jan 08 2025 Brian Read <brianr@koozali.org> 1.0-11.sme
- reload-or-restart postfix after pseudonym change [SME: 12863]

* Sun Dec 29 2024 Brian Read <brianr@koozali.org> 1.0-10.sme
- Quotes round smtp-auth-proxy in templates for main.cf and sasl-passwd [SME: 12836]

* Mon Dec 23 2024 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-9.sme
- fix virtual  expected format: key whitespace value for empty group [SME: 12834]

* Fri Dec 20 2024 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-8.sme
- fix catch-all behaviour [SME: 12382]
  myorigin now is hostname
  in case email sent outside by deamon generic rewrite occurs

* Sun Dec 15 2024 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-6.sme
- add mini-qmail as Message delivery agent  [SME: 12737]
  few other fixes; +x on needed executable files
  migrate old qmail properties used in postfix
  catch all non existing recipient / check BCC working

* Tue Nov 19 2024 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-3.sme
- add requirements [SME: 12737]
- add conf-postfix

* Sun Nov 17 2024 <jpp@koozali.org> 1.0-2.sme
- listen only via sockets
- use both unix user and virtual users
- groups and pseudonyms implemented in virtual maps
- support smarthost with and without auth
- support global and per domain delegated mail server
- support ssl
- uses qmail - recipient delimiter in left part of email.
- all domains set as local domains in mydestination
- message_size_limit 
- local and remote concurency limit

* Tue Oct 15 2024 <jpp@koozali.org> 1.0-1.sme
- Initial code - create RPM [SME: 12737]
  templates from Stefano Zamboni

%prep

%setup -q

%build
perl createlinks

%install
rm -rf $RPM_BUILD_ROOT
(cd root   ; find . -depth -print | cpio -dump $RPM_BUILD_ROOT)
rm -f %{name}-%{version}-filelist
/sbin/e-smith/genfilelist $RPM_BUILD_ROOT \
  --file /sbin/e-smith/systemd/postfix-reload 'attr(750,root,root)' \
  --file /sbin/e-smith/systemd/postfix-pre 'attr(750,root,root)' \
  --file /usr/bin/dotqmail  'attr(0555,root,root)' \
  --file /usr/bin/postqmail-local  'attr(0555,root,root)' \
  --file /usr/local/bin/seekablepipe 'attr(0555,root,root)' \
> %{name}-%{version}-filelist

%clean
cd ..
rm -rf %{name}-%{version}

%pre

%preun

%post

%postun
#uninstall
%files -f %{name}-%{version}-filelist
%defattr(-,root,root)
