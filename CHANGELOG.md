# Changelog

All notable changes are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- **The address is found by its text.** dam looks for a name from your People list above a
  Finnish or Dutch postcode and town, near the usual address area or elsewhere in the top
  half of page 1, and draws the box around that text. "M. Visser" and "Visser Michiel" count
  as "Michiel Visser" there. A document without an address, such as a receipt, has no box.
- **Use it for all letters of rule …** gives an address area you moved on one document to
  every letter of the rule behind it, with Undo. A rule's own address area now also says who
  the letter is for when the rule's folder has no `{person}`.
- **A data folder of your own for an archive.** **Add archive…** can keep the archive's
  settings, index and logs in a folder you choose. A folder that already holds dam data
  is used only after you confirm, with its documents folder shown; nothing is copied or
  deleted. Cloud-synced folders, folders in use and data from a newer dam are refused.
  New endpoint `POST /api/archives/data-folder-check`; `POST /api/archives` takes
  `data_folder` and `use_existing_data`.
- **Change folder…** on the main folder in Settings, Archive folders, for a documents
  folder you moved. A check first says how many known top-level folders the new folder
  lacks. New endpoint `POST /api/archive-folders/main`.
- **Versions.** A file's panel says when a newer version of the document exists and lists the
  versions, with the latest marked (Word, Excel, PowerPoint, OpenDocument, Pages, Numbers,
  Keynote, RTF, text and Markdown files in one folder, by name; latest means last changed on
  disk). **Not a version** takes out a false match. **Move N older to Archive…** moves the older
  ones into a subfolder, with a preview and Undo; its name is a setting in Archive folders.
- **Changed files.** dam tells you when a file's content is no longer what it was: a
  **Changed files** section on Today (only there while something changed), a line in the
  file's panel and the search `is:changed`. It compares the content's hash from before
  and after, so a touched, moved or renamed file gets no notice. **Mark as seen** and **Mark
  all seen** have Undo and leave the file alone. New table `content_changes` (migration
  0049) and endpoints under `/api/content-changes`.
- **Show text** in a file's preview toolbar shows the text read from the file, OCR
  included, so it can be selected and copied. **Search for selection** finds the files with the
  selected text as a phrase. Its right-click menu has **Copy**, **Search for selection**,
  **Select all** and **Show page**. New endpoint
  `GET /api/files/{drive_id}/indexed-text`.
- **Saved searches.** **Save search…** in Browse's filter row keeps the search under a
  name. They are listed in the sidebar under **Searches** with the number of files each
  finds now (up to 500+); a click opens Browse with the search, and the row's tooltip
  shows the query. Saving again under the same name asks to replace it; Update to
  current search, Rename… and Delete (Update and Delete with Undo) are in the row's
  right-click menu. The **?** search help lists them
  as your own examples, and the palette (⌘K) finds them by name. New endpoints under
  `/api/saved-searches` and the table `saved_searches` (migration 0048).
- Search takes `-word` and `NOT word` to leave out files with a word, `kela OR kelan`
  for either word, `"two words"` for a phrase and `word*` for a prefix. `AND` may be
  typed and changes nothing.
- A filter takes a comma list of values, any of which may match: `type:pdf,docx`,
  `tag:insurance,medical`.
  After a comma the suggestions are for the next value.

### Changed

- **Folder fields find folders by several words.** `receipts 2026` now suggests every
  folder whose path holds both words, in any order and at any level, such as
  `Receipts/2026`. Folders that hold the text as typed come first. The filter in the
  folder tree (the **…** button) works the same way.
- Today's Starred section now looks like the tray lists: the same font, row height and
  box. Missing and To Delete hints sit under the name, and a long name keeps its
  Important mark in view.
- A tray row and a bill on Today show ★ when one of the item's files is starred. The file
  stays in Starred as well. **Remove the star** is in the item's right-click menu, on Today
  and in Trays.
- A preview no longer draws the areas of a picture rule that did not match. A rule with
  only a picture area drew them on every file in the Inbox. Its score and best place are
  still in the rule's test and in **Test a document**.

### Removed

- The **To read** tray and its `R` filing code no longer come with dam: it overlapped with
  **Follow up**, whose check-by date is optional. New installs get four trays and four codes.
  An existing install keeps its own `30-to-read.yaml` and `R` code until you delete them (in
  `config/trays/` and Settings → Filing codes); items in the tray stay where they are. The
  `nudge_after_days` tray setting still works for a tray of your own.

### Fixed

- Undoing a folder rename in Activity asked "Undo these changes?" and said "New folders it
  created stay, empty.", which made no sense for a rename. It now asks **Undo the folder
  rename?**, says which folder gets which name back (a special folder by its name in the
  app), and says that the rules, filing codes and settings that followed the folder go
  back too. `GET /api/activity` now gives a folder rename's entry a `folder_rename` field.

## [1.0.0] - 2026-11-01

The 1.0 release. In short:

- The Renew tray, for passports, ID cards, insurance and other papers that expire.
- Collections nest inside each other instead of having groups (converted the first time
  this version opens, after a snapshot).
- Browse holds the Collections and Tags trees, with actions on several files at once,
  Merge into…, Delete… and more right-click menus.
- Your own business ID no longer links all your documents in Relatives.
- The Classic look is gone; New is the only look.

### Added

- **The Renew tray.** A fifth tray for papers that expire (passport, ID card, driving
  licence, insurance, warranty, contract): an expiry date, a kind and an optional lead
  time, with reminders at the kind's lead time (180 days for a passport, 90 for an ID card,
  60 for a driving licence or a contract, 30 otherwise), on the day and once when overdue.
  **Renewed…** asks for the new date and, optionally, the new file: the old file moves into
  an **Expired** folder next to it, Starred and Important pass to the new file, and Undo
  (in the toast or Activity) puts it all back. A locked old file shows **Unlock and move**.
  The Inbox suggests **Renews "<title>"?** when a new document is filed into the folder of
  an open Renew item for the same For, in one batch with one Undo. The Expired folder's
  name is a setting in Archive folders. Tray files gain `choice` and `days` fields, a
  `lead` block, `renew` and the reminder rule `{lead: true}` (see Tray files in the
  reference).
- **More right-click menus.** Inbox files (Quick Look, Open, Show in Finder, Skip, Assign a
  filing code, a tray by name, Add tag, Add to collection, the marks and Move to To
  Delete; on a selection, all of it), tray items in the Trays list and on Today (Mark done
  or Reopen, Move to another tray, Remove from tray, Open item, Open file, Show in folder,
  Show in Finder), Today's starred files, a collection's files and group headings, and
  relatives in the details panel and the connections window (Quick Look, Show in Browse,
  Not related and the ticked files' actions with this file). A menu over a window now opens
  inside it.
- **Rename a folder.** A folder's panel in Browse and its right-click menu (in the list
  and the folder tree) have **Rename…**: the preview lists every
  place that holds its path (index, rules, filing codes, protected and AI-excluded folders,
  ignored Maintenance results) and what stays with it (collections, open tray items, the
  shortcuts in Ongoing and Important, which are made again). It is one entry in Activity,
  and Undo puts the folder and every path back. A taken name is refused rather than given
  `_2`; a change of letter case alone works.
- **Right-click menus.** The sidebar's collections have the same menu as Browse's
  Collections tree (Open, New collection inside…, Merge into…, Delete…, the order), its
  tags Rename…, Merge into…, Pin or Unpin and Delete…, and the Collections and Tags
  captions New collection and New tag. In Browse, a file row has the header's file
  actions plus Add tag… and Add to collection…, acting on the selection as Finder does,
  and a folder (in the list or the folder tree) has New folder inside…, Rename…, Move
  to…, Move to To Delete and Show in Finder. A greyed entry says why. ⇧F10 or the menu key opens the
  focused row's menu. The browser's own menu now shows only in text fields.
- **Your own business ID.** In Found in this document, **Mine** marks a business ID as
  yours: it names no sender, links no files in Relatives and does not count for `id:*`.
  Settings, Senders shows it as Yours, with **Not mine** to undo it. This closes the
  follow-up named in the 0.9.0 release notes: your own business ID no longer links all
  your documents in Relatives.

- In Settings, Senders, the number of documents is a link that opens Browse on the
  documents carrying that business ID.
- **Collections and tags in Browse.** The tree beside Browse's panes switches between
  Folders, Collections and Tags. A click on a collection or tag lists its files from the
  whole archive, as a search with its chip; the tag list has a box that narrows it.
- **Actions on several files in Browse.** With files ticked, **Selected** adds or removes a
  tag, adds to or removes from a collection, and, in a collection, moves them to another
  one, each with Undo. That is how a tag or a collection is split.
- **Merge into…** for a collection: its files, inner collections, note, checklist and
  summary go into the one you pick, and it is removed.
- **Delete…** for a collection removes it and the collections inside it, never a file. The
  sheet lists what goes. Merge and delete have no Undo; a snapshot is taken first.
- Browse's Collections tree has **Show closed**, and the Tags tree **New group**.
- **`collection:`** finds a collection whose name has a quote mark in it.
- **Show in folder** in Relatives: on the card of a relative in the Relatives window, and
  on both sides of Quick Look's compare (**Is this related?**), beside Show in Finder. It
  opens the file's folder in Browse with the file selected.
- **Due dates in Browse.** A file with an open tray item shows the tray and its date on
  its row, in the folder view, Files and search results, coloured by urgency as on a
  collection's page.
- **`id:*`** finds every file that has a business ID, whatever it is: `from:Telia id:*`
  lists Telia's documents that carry one.
- **`iban:` and `domain:`** find the files that carry an IBAN or a web or mail domain:
  `iban:*` any IBAN, `from:Telia iban:*` Telia's documents with one, `-iban:*` the files
  without; `iban:FI21...` and `domain:kela.fi` one value. The Index sheet gives each count
  found with the search that lists those files.
- **`*` for "any" in more filters.** `tag:*`, `collection:*`, `from:*`, `for:*` and `tray:*`
  find files with any tag, collection, sender, person or open tray item, and with a `-` the
  files without: `-tag:*` lists what still needs tagging, `id:* -from:*` what has a business
  ID but no sender yet.
- A Netherlands country pack: the betalingskenmerk, the btw-id, the KvK-nummer (near its
  label) and the RSIN (right after its label), the address area of a Dutch letter, and
  commented Netherlands example rules with a layout. A nine-digit number without the RSIN
  label is never read, so a BSN is not stored. The label words and the address area are
  estimates to be checked on real Dutch post.
- A Dutch language pack: due-date and total labels, month names, stopwords and
  document-kind words. Tesseract reads Dutch as `nld`.
- First run offers the Netherlands next to Finland, guessed from a Dutch browser language
  or the Amsterdam time zone.
- One document can have its own address area, or none: in the New look, Draw a box
  offers **Address area for this document only**, **No address area on this document**
  and **Use the usual address area**. Moving the address area on a document changes that
  document only, at once and with Undo; the area for all letters is set in Settings. The
  line saying which area a document uses shows whenever the areas are shown, and always on
  a document that has none.
- **The address area from a sample letter.** In the New look, Settings, Reading documents
  has **Choose a sample letter…** under Address area: pick a PDF, JPG or PNG on your
  computer, drag a box around the address on page 1, see which lines of the letter fall in
  it, and **Use for all letters**. The letter is read in a temporary file and removed; it is
  never added to the archive or the index. Documents with their own address area keep it.

### Changed

- **Today, Inbox and Browse stay in view.** The sidebar scrolls only the sections under
  them (Trays, Collections, tags and Archive), so the three main pages, and the Inbox as a
  drop target, are always one click away.
- **Fewer snapshots.** Deleting or merging a collection that holds no files, notes,
  checklists or summaries no longer takes a snapshot (the sheet says so), and dam keeps
  only the newest five of the snapshots it takes by itself before a change. Snapshots you
  take, import or keep before a restore are never removed.
- The README shows its screenshots in light mode only, retaken with collections and tags
  in Browse and the nested collections; the dark copies are gone. The user guide gains the
  search palette (⌘K) and says that a row's tray tag opens the item in its tray.

- **Not related** on a relative's card in the Relatives window is a button like Quick look
  and Relatives, no longer a link, since it marks the pair. The card's four buttons sit two
  by two in equal columns: Quick look and Show in folder, then Relatives (renamed from Its
  relatives) and Not related. The window's side panel is a little wider so the keys fit.
- **The Collections and Tags pages are now Browse's trees.** The sidebar's Collections and
  Tags captions open Browse with that tree, and old links (`/collections`, `/collections/7`,
  `/tags`, `/starred`) forward there. Important keeps its page.

- **A collection in Browse puts its name and actions in the pane's bar**, as icons with
  tooltips, instead of a header of its own; folded details take one line. The collection
  and tag trees have right-click menus (new collection inside, order; rename, merge, pin,
  group, delete for tags) and a **+** for a new collection or tag.
- **A collection opens in Browse.** Its header and details (summary, Needs attention, note
  and checklist) sit above its files, and **Hide details** folds them to one line that each
  collection remembers. A file from an inner collection says which. Important keeps its
  own page for its groups.
- **Summaries are edited where they stand (New look).** A click on a file's or a
  collection's summary makes it editable, and it saves when you click elsewhere; **Write a
  summary** and **Edit** are gone. A collection's summary now has the file panel's summary
  box. The note's label ("Note on this file") is the Notes heading's tooltip, and Notes and
  Checklist on a collection are as far apart as other sections.
- **A tray item opens in its tray from Browse.** The tray tag on a Browse row opens the
  item in its tray when clicked, and in the file panel the tray chip has an arrow and says
  which tray it opens.
- **Collections nest instead of having groups.** Only Important keeps groups. The first
  time this version opens, the groups of other collections become collections inside
  them; their folders in `##. Ongoing` stay where they are (a snapshot is taken first;
  the guide lists the few that change). Dragging a file from a collection's page onto
  another collection of the same tree moves it there, with Undo.
- **The Index sheet adds up.** Files in the archive shows a Total and the four states that
  make it up, with the missing files apart; Other indexes shows Page 1 and Business IDs, each
  as how many of how many.
- **The other indexes say what they found and whether they are still reading.** Business IDs
  says in how many files business IDs, IBANs and domains were found, and Page 1 on how many
  pages it found text; a turning circle shows an index that is still reading, a check one
  that is done.
- The address area setting moved from Filing rules to Settings, Reading documents. It
  says whether it follows the countries or was set by you, and **Reset to default** makes
  it follow the countries again.
- Turning a country on in Reading documents also turns on its languages.
- Every document's business IDs are read once more from its stored text, since the
  Netherlands pack is new.

### Removed

- **The Classic look.** New has been the default since 0.9.0 and now has everything
  Classic had, so Classic, its card in Settings, Appearance and the Ctrl+Alt+L shortcut
  are gone. A browser that was set to Classic opens in New. Two Today cards that only
  Classic had go with it: Search (use the search palette, ⌘K, or Browse) and Clear (every
  tray keeps its place on Today and an empty one says so).

### Fixed

- In the sidebar, a collection with both a file count and collections inside it drew the
  count over its fold chevron. The count now stops short of the chevron.
- A relative's right-click menu with several ticked offered Quick Look, Show in Browse and
  Not related for the clicked file alone under a heading that named them all. It now leaves
  out the one-file entries and has **Mark 2 as not related** (with the count), with one
  Undo for all.

- A new picture rule's areas no longer show on every other document in the Inbox. Only a
  picture rule that its picture alone held back (its words fit the document) is drawn there
  for diagnosis.

- An open search (such as `id:*` in Browse) looks again after you mark a business ID as
  yours or name a sender, instead of showing the old results.
- An image just over Pillow's size limit for a safe decode is left out of a PDF export, as
  one far over it already was, instead of being decoded anyway.
- **Fewer things taken for dates.** A lower-case "may" or "march" is a word, not a month
  (English month names count when written with a capital), and a version or a phone number
  written like a date ("version 1-2-2026", "puh. 09-12-2026") is no date.
- **`id:`, `iban:` and `domain:` take a value as you would write it.** `id:www.kela.fi` and
  `id:info@kela.fi` find kela.fi, and `a-b.fi` is no longer taken for `ab.fi`. Searches by a
  value are also quicker on a large archive.
- **Found in this document stays current**: it updates after you change the countries in
  Settings, and while the background reading of identifiers is still going.
- **First-run setup says why** it could not save the countries, instead of failing.
- In Reading documents, **Reset to default** lines up with the address area fields and
  **Save address area** sits on the left.
- **Relatives no longer runs into the identifiers above it.** In the file panel a hairline
  and a little space now separate what the document mentions from its Relatives.
- Saving the People list no longer pins the address area: it is sent only when it
  changed, so it keeps following the countries.
- Browse's Folders, Collections and Tags switch shows only its icons, centred in their
  boxes, at any width; the names are the tooltips.
- A tag box with tags in it has the same space above the tags as between the tags and the
  typing line.

## [0.9.0] - 2026-10-29

First public release. In short:

- Inbox filing: dam suggests a name, folder and tags for each new file in
  `##. Organize`; you preview the change, confirm, and can undo it.
- Browse and full-text search over file names, text and OCR (Apple Vision on macOS,
  optional Tesseract on Windows and Linux).
- Trays, including To pay with the Finnish bank barcode read from bills, plus Today and
  reminders (desktop and e-mail).
- Collections with groups and child collections, kept in a managed `##. Ongoing` folder;
  export of a collection.
- Activity page that journals every change, with undo of a whole batch.
- Quick Look previews, drag and drop, keyboard shortcuts, and a two-pane Browse.
- Optional AI (your own Anthropic key, in the OS keychain): suggestions, summaries and
  questions, only on click, after a preview of exactly what is sent, with a monthly
  budget and a call log.
- First-run setup: `dam init` or a welcome screen finds your cloud-drive folders
  (Google Drive, OneDrive, Dropbox, iCloud Drive, Nextcloud and others) and asks before
  saving anything.
- Several archives: add a test or demo archive next to your real one and switch between
  them (menu in the sidebar, `dam archives ...`, `dam --archive NAME ...`). Each has its
  own settings, index, logs and reminders; forgetting one never deletes a folder.
- Cross-platform install for macOS, Windows and Linux, with CI on all three.
- Safety by design: never deletes your files, every change previewed and undoable,
  local-only server on `127.0.0.1`.
- Optional `dam[msg]` extra for Outlook `.msg` e-mails (GPL-3.0 dependency, not part of
  the core).
- MIT licence.

Everything below was added, changed or fixed on the way from that outline to this release.

### Added

- **Senders named from their business ID (New look).** Settings has a new section,
  Senders, under This archive: each Y-tunnus found on two or more documents, most documents
  first, with the company name printed next to it (read from the documents' text). Confirm
  a name once and it becomes From on every document with that Y-tunnus, also on documents
  read later; a From or For you set yourself is never changed. Clear takes the names back,
  and the toast after each change has Undo. Documents are read again once in the
  background to find the names.
- **Business IDs, IBANs and domains are remembered.** dam reads the business IDs (for Finland
  the Y-tunnus, also in its VAT form), IBANs and web or mail domains from each document's
  text, in the background and without opening the files again, and keeps them up to date when
  a document changes. The file panel shows them under **Found in this document**, each linking
  to the other files that carry it; the search filter `id:` finds them (`id:0112038-9`);
  Relatives links documents with the same business ID; Settings, Indexing says how far the
  reading is. Mail services anyone can use (Gmail, Outlook and the like) are left out.
- **Reading documents.** Settings has a new section, Reading documents, under This archive:
  where your post comes from and the languages your documents are written in (not dam's own
  language), each listed with what it adds, English always on. The first-run screen asks once where your post
  comes from (Finland or another country). Without Finland, dam no longer looks for the
  viitenumero, and a rules file it writes later has no Finland examples (yours stay as they
  are); RF references, IBANs, dates and amounts are
  still read. An archive that never chose reads as Finland, as before.
- **More of a bill is read.** IBANs of any SEPA country (each checked against its country's
  length), amounts written `€ 1.234,56`, and dates written `15-10-2026`, `15/10/2026`,
  `15. lokakuuta 2026`, `15 oktober 2026` or `October 15, 2026`.
- **Rename the special folders (New look).** Settings, Archive folders, Special folders lists
  the Inbox, Ongoing, Important and To Delete folders with a Rename for each. You type a new
  name (it may start with `##.` or not), and a preview lists every place that holds the old
  name and what happens there: the folder on your disk and its index paths, the settings, your
  rules and filing codes, and the shortcuts dam keeps in Ongoing and Important (renamed,
  rebuilt or still valid), plus a note when your archive is in Google Drive that the rename has
  to sync. It is refused while a move or other job runs, when a disk is not connected, or after
  an interrupted operation. The rename is one entry in Activity; a toast offers Undo, and Undo
  gives back the folder name, the settings line, the rules and the paths. If dam is stopped
  half way, it finishes (or takes back) the rename the next time it starts. A snapshot is taken
  first, and Undo puts back exactly the values the rename changed. Editing
  `settings.yaml` by hand still works.

- **One file panel for Browse, the Inbox, the trays and a collection (New look).** The panel
  on the right shows a file the same way everywhere: its name (click to rename) and folder
  (click to move) with the lock, then one row of boxed icon buttons on the right (like the
  preview's toolbar), then tags, collections (a box like the tags: chips and a field with
  suggestions), the summary, Relatives, the preview and the note. Each tooltip names its key,
  for example "Quick Look (Space)". The row's first part is for looking: Open, Quick Look,
  Show in Finder, Show in folder (a collection and a tray: the file's folder in Browse),
  Relatives, Ask AI. The second part is for filing: Who sent it, Who it is for, Put in tray,
  then Star and Important, then Back to inbox, and Move to To Delete last in red. A narrow
  panel wraps the row in those two parts. Only what applies is shown: no Back to inbox for a file in
  the inbox, Restore for a file in To Delete, and a button that cannot run now stays with its
  reason in the tooltip. The long list of actions in Browse's panel is gone (Rename, Move to,
  Tag and Add to collection are done in place, and their keys still work). In the Inbox the
  filing form sits right under the icons, with File it, Skip and To Delete below; in a tray
  the item is one column as in Browse (dates, Mark paid, the files, then the file's panel at
  full width, then checklist, note and history), with Remove from tray in the item's header;
  in a collection the Group comes under the collections and Remove from collection is an icon
  of the row. With several files selected, the summary comes
  with the icons that apply to many (Move to, Add to collection, From, For, Star, Important and
  the bin).
- **A Relatives button on Browse file rows (New look).** Beside the Quick Look eye, a
  Relatives button appears when you hover or focus a file row (folders, links and files in
  To Delete have none). It opens that file's Relatives window without changing your
  selection.
- **Clearer Browse view switch (New look).** "Folders" is now "This folder" (its subfolders
  and its own files) and "Files" is "All files below" (every file in this folder and its
  subfolders, in one list), each with a tooltip, also in the narrow View menu. They work
  as before.
- **A Choose... button for archive folders (New look).** Next to every typed folder path
  (first-run setup, Add archive with a demo archive, and Settings, Archive folders, Add
  folder) a **Choose...** button opens your operating system's own folder window on this
  computer and fills the field with the folder you pick. Cancelling changes nothing; where
  no folder window can be shown (for example Linux without zenity or kdialog) a short
  message says to type the path, which always still works. The window only asks for a
  folder: dam creates and changes nothing.
- **Search suggestions in the search palette and Browse.** Typing a filter such as `tag:in`
  or `collection:ho` in the palette (Cmd+K or Ctrl+K, or the search field in the sidebar)
  lists the matching tags, collections, senders, people, trays, folders, types and `is:`
  words below, and a few letters of a filter name (`co`) offer `collection:`. Arrow keys
  move, Enter or Tab puts the value in the box (in quotes when it has spaces, at the caret,
  so `tag:insurance collection:"House sale" water` works), and Esc hides the list before it
  closes the palette. Browse's search box takes Tab the same way and now announces its
  suggestions to screen readers.
- **A last row in the search palette: "Search the archive for ...".** It opens Browse's
  search with exactly what you typed, filters included.
- **The New look: Activity, Maintenance and Settings laid out as drawn.** **Activity** has a
  header with the count ("8 changes, undone one at a time") and the **Changes / AI calls**
  switch; the search now sits first in the filter row, with the four filters and **Expand
  all** after it (under about 820 pixels they fold behind **Filters N**, search stays).
  Rows are a little taller and an opened change is tinted; a change that cannot be undone
  (already undone, an undo, or interrupted) shows **Details** or **Review** where Undo
  would be, and an undo is marked "You". **Maintenance** is a list of checks, each a row
  with its name, a status line ("3 empty folders · today 14:10", "None found", "Not checked
  yet") and one **Check** (then **Check again**) button, then what it does and its result;
  this browser remembers when each check last ended, and Reset all forgets that too. The
  header holds **Collapse all** and **Reset all**. **Settings > Appearance** has a title
  that says it is kept in this browser, then Look cards the full width of the section,
  **Theme** as Light / Dark / Auto radios, **Layout** with Reset layout beside its text,
  and an **Archive colour** note whose **Manage archives** link opens that sheet. The
  Settings list is a little wider. Classic is unchanged.
- **The New look: Browse with two panes starts without the folder tree.** The second pane
  mostly shows what the tree shows, so the **Folder tree** button in the header now also
  appears with two panes and shows or hides the tree beside them; the choice is remembered
  per archive and cleared by Reset layout. One pane keeps the tree as before.
- **The New look: collections and trays laid out as drawn.** A **collection** now has one
  header across the page: a line saying where it sits ("Collection, no parent, Put inside
  another collection…"), its name, a state pill (Open, Closed, Built in), "7 files, 4 groups",
  and the buttons **Add files**, **Show folder**, **Export…** and the "..." menu (a new
  **Add files** finder puts any file of the archive in the collection). Below it come the
  notice, **Summary** (as text, with Summarize with AI… and Edit), **Needs attention** (a
  list: the tray and date, then the item or file), your **Files by group** as one bordered
  tree with **New group** in its heading, and **Notes** beside the **Checklist**. The selected
  file's panel has its **Open**, **Show in folder**, **Note on this file** and **Remove from
  collection** buttons under the preview, with its other actions (tray, inbox, move, star and
  so on) as a row of icons below them. In a **tray**, the list pane has its own header (name,
  count, Add file, Open and Done with their counts) and a second line on each row (who it
  waits for, how many files, the checklist), and the item pane has its own header with
  **Move to tray…**, the file's actions and Close; the Check by and Waiting for fields sit in
  a card with **Mark done** (and its key d), then the files on the item, checklist, note and
  history stand beside the summary and the document. Starred, Important, nested collections,
  reordering, drag and drop, Pay mode and every other feature work as before. Classic is
  unchanged.
- **Relatives (New look).** The file panel has a new block, **Relatives**: the other files
  this one belongs with, and why. A file is a relative when it shares a folder, sender,
  collection, tag, IBAN, reference number or person with this one; each row says which, and
  the best match comes first. A relative still in the inbox is shown first as "not filed
  yet". Tick some and act on them together with this file: **Tag…**, **Add to collection…**,
  **Move to folder…**, **Link them here** (a link in this file's folder) and **Link this file
  there** (a link to this file in each of their folders, as one batch with one Undo). Every
  action shows what it will do first and has Undo. The crossed eye on a row says the two files
  are **not related**: they stay out of each other's list, and **N marked not related** brings
  them back. Classic does not have the block; nothing in your archive changes when you look.
  The block is also on a tray item (for the file shown) and in the inbox filing panel, where
  it shows where files like this one were filed; Quick Look has a **Relatives** button from
  any list, and Browse's details list **Relatives…** with the other actions. A file inside a
  folder that is in a collection counts as being in that collection. Help explains it with a
  diagram.
- **Show connections for Relatives (New look).** The Relatives block has a **Show connections**
  link that opens the folder outline cut down to the folders with a relative, with an arc from
  this file to each one (thicker for more in common, orange and dashed for a file not filed
  yet). The **In common** strip lights up the files that share one value. Pointing at a row
  shows exactly what it shares in a card in the panel on the right, beside the outline rather
  than over it; the panel also has the block's actions plus **2+ links**, **Same sender** and
  **Outside this folder**. Quick Look from Relatives now shows this file beside the relative
  with what they share, and **N** (Not related), **→** (Skip) and **Y** (Related, next) to go
  through them. Each side zooms on its own (`+` and `-` zoom the side clicked last), and
  **Move together** makes both zoom, scroll and turn pages as one.
  Click a relative's name (or press **Enter**, or **Its relatives** on its card) to see that
  file's own relatives in the same window, and keep going from file to file; the trail at
  the top and **Back** (or **Backspace**) lead back, and the file you came from is marked.
  A folder with several relatives gets one arc to its name and short branches to its files,
  and pointing at a file brings its arc forward, so a busy window stays readable.
  Folders that only lead to one other folder share a row (**11. Bills & Receipts / 2026**),
  so the outline is shorter.
- **Find more relatives with AI (New look, optional).** When AI is on, the Relatives block
  and window have **Find more with AI…**. It first shows what will be sent: this document's
  name, folder and first 2,000 characters, and up to 28 candidate files (chosen by a free
  local text search, without files from excluded folders, in To Delete, marked not related
  or already relatives), each with its name, folder and 300 characters. Nothing leaves
  until you press Send; the worst-case cost and this month's spend are shown. The files the
  AI picks appear as extra rows marked **AI** with a one-line reason, in the block and as a
  dotted arc in the window. You can tick, tag, move, link, Quick Look or mark them **Not
  related** like any relative; nothing is stored until you do something with them. **Hide**
  removes them, and asking again for the same files is answered from earlier at no cost.
- **The New look: Browse laid out as drawn.** A **folder tree** on the left (the top folders of
  every archive folder, each opening onto its subfolders when you expand it; the folder each
  pane is in is highlighted and marked L or R, and its parents open by themselves). Click a
  folder to open it in the active pane, use the arrow keys, Enter and Home / End to move
  through it, or drop files or a folder on it to move, link or copy them as on a breadcrumb
  step. Beside the panes, also with two, the **details panel** shows the selected file (or a
  summary for several files: how many, how big, where, which collections) with a list of
  **actions and their keys** (Open, Quick Look, Show in Finder, Move to…, Rename, Add to
  collection…, Put in tray…, Tag…, Say who sent it, Back to inbox, Ask AI, Star, Mark
  Important, Move to To Delete) that replaces the row of icon buttons in the header. The header
  now reads Browse, search and **Split** (see Changed for the pane controls). The
  pane you are not in shows how many files it holds instead of its tools, and a list says
  "2 of 9 selected". When the window gets narrow the details fold behind a **Details** button
  first, then the folder tree behind a **Folders** button, then the two panes into an L / R pair of tabs. Both dividers are remembered and
  double-click resets them. The demo archive has deeper folders and long names to try it on.
  Classic is unchanged.
- **Pay mode steps through your bills.** Pay mode now says "Bill 2 of 5 · 412,90 € open in
  total" and has **Previous bill** and **Next bill** buttons (the ← and → keys too) that go
  through every open bill, across all your bill trays by due date, without closing. The
  barcode, the values, the title and **Mark paid** follow the bill on screen, and **Mark paid**
  now marks it paid at once (today's date, with a toast to undo it; a form only when your tray
  asks for a value) and moves on to the next bill. Works in both looks.
- **The New look: Today laid out as drawn.** A headline built from your counts ("One bill is
  overdue, seven documents to file") with **Start filing** and **Customize**, the Convert notice
  as one line, four tiles (**To file**, **Overdue**, **Due in 14 days**, **Waiting on others**,
  each linking to what it counts), and two columns. On the left a **To pay** table with each
  bill's due tag and amount, **Pay** (opens Pay mode on that bill) and **Paid**, the overdue
  bill opened up with its copy buttons and note, and every other tray as a short list with
  **Show all**. On the right the **Inbox** summary with a bar for the files the rules
  recognised and Ask AI, **Collections to do**, **Starred**, **Reminders** and **Search**.
  **Customize** turns the sections into an arrange mode (fold, Move up and Move down, drag by
  the heading, **Reset layout**), kept apart from Classic's arrangement. In a narrow window the
  right column moves under the left. Classic is unchanged.
- **Skip a file in the Inbox.** **Skip** (or the **s** key, in both looks) leaves the file you
  are looking at where it is and goes on to the next one in the list, round to the first from
  the last. Nothing in the archive changes. In the New look Skip is a button at the foot of the
  filing panel and **s** is in the shortcut list.
- **Edit the rule behind a suggestion.** When a rule gave the filing suggestion, the New look's
  filing panel says "Suggested by rule ..." and **Edit rule** opens that rule in the rule sheet,
  with the document on screen as the one it is tested against.
- **A picture area shows how this document scores.** Under **Match needed** the rule sheet says
  "This document scores 0.97. Lower is looser, higher is stricter." for the document the rule
  is made from or edited with, whether or not it matches, so the slider can be set with a
  real number in front of you.
- **The New look: the Inbox, Draw a box and the rule sheet laid out as drawn.** The list has a
  header with the number to file and an **All / Bills / New** filter with counts (Bills: the
  scan found a due date or an amount; New: no rule suggests anything yet). A row shows a title,
  the file's own name and date, and one pill: how many days overdue, the due date, the amount,
  the rule, or "Not recognised"; the foot says what is checked and has a **Shortcuts** list
  (**?** opens it). The document has one bar with its name, the zoom, **Draw a box**, **Open** and
  a **...** menu for Print, Open in window and Show in Finder. The filing panel has its own
  header (rule, title, star, Important, lock, Ask AI), the form, and a foot that says what
  filing will do ("Renames and moves 1 file, adds it to To pay. Undo any time.") with Skip,
  To Delete and File it. From and For are two buttons side by side. In Draw a box, each box has
  a number and a colour on the page and in the panel, its words as chips, and the panel ends with
  **Back to filing** and **Make a rule...**. The rule sheet has a header with what it is made from
  and a close button, labels in a column beside what they set, "The proof", and **Save rule**.

- **Search and jump (Cmd+K, Ctrl+K elsewhere).** One box that finds files, folders, collections,
  trays, tags and the screens themselves as you type. The arrow keys move, Enter opens the
  choice where it lives (a file opens in Browse with it selected, a folder in Browse, a tray,
  collection or tag on its page), and Esc closes it. It works in both looks and also while you
  are typing in a field. In the New look the sidebar has a search field under the archive's
  name that opens it, shown as an icon when the sidebar is narrow.
- **The New look: the sidebar as drawn.** The archive block shows an initial tile, the name and
  under it where the archive folder lives and how many files it holds (for example "Google
  Drive · 2 418 files"). Rows have a drag handle on hover where they can be moved (collections),
  collections show how many files they hold, and Collections has a **+** that takes you to the
  new-collection field. Pinned tags and recent tags are their own sections, the Tags screen is
  a row under Archive with the number of tags, and the foot shows how many files are searchable
  and what is waiting. The archive block, the search field and the foot stay in place while the
  list scrolls.
- **Mark a bill paid from Pay mode.** The large barcode (press **b** on a bill) now has
  the tray's own done button, such as **Mark paid**, next to **Close**. It closes Pay mode
  and opens the same form as the button on the bill, so you confirm the paid date there
  as before.
- **Reset layout.** **Settings, Appearance, Layout, Reset layout** forgets every pane width
  you dragged (Browse, Inbox, Trays, collections, for every archive) and the order and
  folds of the cards on Today, in this browser. A message says it is done and has Undo.
- **Open a folder from Activity.** Operations in Activity that name a folder (a folder moved
  on one disk or to another disk, renamed, made, or sent to To Delete) now have the same
  **Show in Browse** icon as files: Browse opens at that folder with its contents shown.
  If the folder was moved or renamed since, or a folder above it was, the icon leads to its
  place now and the entry says "now at ...". A folder deleted by hand reads "no longer in
  the archive", with no link. Nothing changes when you look.
- **The New look: Activity, Maintenance, Settings and the rest.** In New, Activity is a list of
  hairline rows under day captions: who made the change (You, CLI, Auto), the title, its state,
  the time in the fixed-width font and Undo, with the paths of each operation under it. In a
  narrow window the four filters fold behind a **Filters N** button (N is how many are in
  use). Maintenance shows its checks as one list of rows, with **Collapse all** and **Reset all**
  as text buttons and a longer subtitle. Settings has a 200 px list on the left with **This
  archive** and **This browser** groups, and the section beside it. Help, Tags, Ask, the
  viewer window, the first-run screen and the archive sheets got the same type, hairlines and
  fixed-width paths, so nothing in New looks unfinished. Classic is unchanged.
- **Try the new look.** dam has a second look, **New**: calmer colours, a fixed-width font
  for figures and file names, and a darker mode with warm greys. For now only the colours,
  fonts and corners change; the screens themselves follow step by step. **Classic stays
  the default** and looks exactly as before. Switch in three ways: **Settings, Appearance,
  Look**; the small **Look: Classic / New** switch at the bottom of the sidebar; or
  **Ctrl+Alt+L** anywhere (not while typing in a field). The choice is kept in this
  browser. The sidebar switch and the shortcut are temporary and go once New is complete.
- **The New look: sidebar and controls.** In New the sidebar has a warm grey background,
  small-caps section captions with the fold chevron in front, a blue fill for the current
  page, counts in the fixed-width font, and urgent counts (Today) as a red pill. Pinned tags
  keep showing first in the Tags section. In a window 960 px wide or narrower the sidebar
  becomes a 60 px icon rail: icons only, the name and count on hover, and a small badge
  for urgent counts. Buttons, fields, segmented controls, tags, chips, menus, dialogs,
  toasts, tooltips and keys have the New look too, with blue focus rings, and thin scroll
  bars. Classic is unchanged.
- **The New look: Inbox, Draw a box and the rule sheet.** In New the Inbox is three panes
  with a divider between each: the list, the document on a grey desk, and the filing panel
  (drag a divider to resize it, double-click to reset; both widths are kept). The panes no
  longer stack in a narrow window. Under about 1000 px the list folds behind an **Inbox N**
  button that opens it over the document (Esc closes it), and the document's smaller
  tools (Print, Open, Show in Finder, Open in window) hide when its toolbar is narrow. The
  chosen file in the list has a calm blue fill, file names, dates and figures are set in
  the fixed-width font, the trays are one even row, and the title of the list no longer
  runs into "Reading filing codes…". **Draw a box** shows "Boxes on page 1" in the filing
  panel's place, with the box numbers on the page. In the rule sheet **Words match** is a
  segmented control, the name has chips for its patterns ({year}, {doc_date:%Y%m%d},
  {stem}, {person}) that put themselves into the field, and the proof stands in a column
  beside the rule, with the share of filed documents that would land where they are as a
  figure and a bar. When the sheet is under 900 px wide the proof folds into one line in
  the footer, and **Show proof** opens it under the form. Classic is unchanged.
- **The New look: Today and Pay mode.** In New, Today keeps its cards (fold them, drag them
  by the header, move them with Alt+Up and Alt+Down, **Reset layout**) but sets them calmer:
  hairline cards, a small date above the greeting, amounts, dates, IBANs and references in the
  fixed-width font, and Due and Overdue as pills. The two columns stay side by side in a narrow
  window and fold into one only when Today itself is very narrow. Pay mode (the large barcode)
  fills the window: the bill's title and amount in large type, one card per value (IBAN,
  reference, amount, due date) with its own **Copy**, the barcode on white paper exactly as
  before, three short steps for paying with it, and **Copy barcode number** and **Done** in the
  footer. Classic is unchanged.
- **The New look: Browse.** In New every pane header is one line: back and forward, the
  path, and the tools. A long path drops its parents first (the whole path is the tooltip),
  and a pane narrower than about 480 px folds its collection filter and Folders / Files into
  one **View** menu. File names are set in the fixed-width font, sizes and dates sit right
  aligned, a selected row has a calm fill, and the **Quick Look** eye shows at the row end
  on hover. With two panes there is a divider between them (drag to resize, double-click to
  reset, the place is kept), each pane is marked L or R, and the panes never stack. Under
  about 1120 px the details panel moves behind a **Details** button that opens it over the
  list; under about 760 px **Two panes**, **Swap panes** and **New folder** fold into a **...**
  menu; and in a very narrow Browse the two panes become **L** and **R** tabs. A narrow pane
  gives up its folder, size and date columns before the file name. The Move / Link / Copy
  choice of a drop has each way's description under its name and the line "Holding ⌥ while
  dropping picks Copy." on its own. Everything Browse did before is still there. Classic is
  unchanged.
- **The New look: Collections and Trays.** In New a collection's header is one line: the
  title shortens with an ellipsis (the count after it goes first), and the buttons keep
  their place. The groups and files are one bordered card with file names in the
  fixed-width font and the status pills at the row end, and the note and checklist sit side
  by side. The selected file's panel keeps its draggable divider, and the two columns never
  stack. When the page is under about 900 px wide the panel moves behind a **File details**
  button that opens it over the list, with the file's actions on top; under about 760 px
  **Show folder** and **Export...** move into the **...** menu. Starred and Important are
  the same page. The trays show the tray's name, count, **Add file** and **Open / Done** as
  the list's header, with a calm fill on the chosen item, names that end in an ellipsis and
  amounts and dates in the fixed-width font. The item has its fields (Check by, Waiting for,
  Mark done or Mark paid) in one panel, a title of up to two lines, and, when the window is
  wide enough, the document beside the details. The divider between the list and the item
  is kept as before and the panes never stack. Everything the collections and trays did
  before is still there. Classic is unchanged.
- **Open a file from Activity.** Each operation in Activity that names a file has a
  **Show in Browse** icon that opens Browse at the file's folder with the file selected
  and shown on the right. When the file has been moved, renamed or marked for deletion
  since, the operation says where it is now and the icon leads there; a file deleted by
  hand (or moved outside dam and not reconnected) reads "no longer in the archive" and
  has no link.
- **Keep ##. Ongoing and ##. Important up to date after a Google Drive restart.** When
  Google Drive for desktop restarts, the links and folders dam made there can come back
  with a new device number, and dam then left them alone for good ("looks different from
  before"). The new Maintenance check **Left alone after a Drive restart** lists them.
  When only the device number changed, the same way for every one of them, **Take over**
  shows a preview and then lets dam keep them up to date again; nothing on disk changes,
  and **Undo** in the message afterwards puts the old numbers back. Anything else (a new
  inode number, entries from more than one device) stays left alone and the check says
  why.
- **Reconnect files moved outside dam.** A file without a Google Drive id (on Windows and
  Linux, every file) that you renamed or moved in Finder or File Explorer used to lose its
  tags, notes, collections, tray items and the rest: dam saw a new file and marked the
  old one missing. The new Maintenance check **Moved outside dam** pairs the two by size
  and content, shows what would move, and **Reconnect** gives the file back what it had.
  Only dam's own records change, and **Undo** in the message afterwards puts them back as
  they were (what you gave the file since stays with it). A file whose content matches
  more than one file is listed but left alone.
- **Move a folder in Browse.** Drag a folder row onto a folder, the other pane or a
  breadcrumb, or use **Move to…** in its panel. On the same disk it is a rename. To a
  folder on another disk, dam copies and checks every file in the background, and only
  when all are copied moves the original folder to the To Delete of its own archive
  folder. **Stop** leaves the original whole; moving the folder again finishes the job
  without duplicates, and if the original changed meanwhile nothing goes to To Delete.
  Links inside the folder are not copied (they go to To Delete with it), and the preview
  warns about links that would point to nothing. Collections and notes on the folder
  follow it, and **Undo** puts everything back (after a Stop and a second move, undo the
  second move first). A folder holding two names that differ only in case or accents is
  not moved to another disk until one is renamed. Breadcrumbs now also take files.
- **Compare and resolve same-name files in Duplicates.** Files with the same name but
  other content (versions of a document, or a PDF saved twice) now open side by side in
  one window with **Compare side by side**, with **Keep this one** under each. They get
  the same choices as identical copies (leave, To Delete, or replace with a link), but
  each starts as leave and the preview says they are not copies. This replaces the old
  link, which only opened the two folders in Browse.
- **Quick Look in Duplicates.** The eye button on each copy, and on each same-name
  file, shows it in Quick Look without leaving Maintenance; ← and → move through the
  other files listed.
- **Give an inbox file a filing code in the app**, as if it had a sticker. Press **c** in
  the Inbox (or click the QR button), pick a code, and the selected files fill in from it
  and join File N marked. Nothing is written into the files; × on the form or Undo takes
  the code off. A code you assign wins over a folder or sticker code on the same file.
- **Swap the panes in Browse.** With two panes, the button next to **Two panes** swaps
  them: each pane keeps its folder, filter, view, sort, history and selection on the
  other side.
- **Quick Look from a file row.** With two panes, hovering a file shows an eye button at
  the right end of its row; it opens Quick Look on that file.
- **Diagrams in Help.** Under **How dam works**, Help now shows how a document goes from
  paper to its folder, where a filed document ends up, when each tray reminds you, how
  every change is previewed and can be undone, and what stays on your computer. They
  follow the Light and Dark appearance.
- **Print a document from its preview.** The printer button next to the zoom buttons (in
  the file view, Quick Look and the viewer window) prints a PDF, every page of it, or an
  image through the browser's print dialog.
- **Snapshots** (Settings, Snapshots): take a snapshot of an archive's database and
  settings while dam runs, and restore one. Before a restore dam asks whether to take a
  snapshot of the current state first. **Export** saves a snapshot through the browser so
  you can keep it on another disk or in the cloud, and **Import…** adds one back (checked
  in full first), also on another computer, where the archive folder may have another
  path: after you confirm, that snapshot is restored with this archive's own folders. The
  replaced settings are moved aside, never deleted, and a snapshot from an older version
  of dam is updated when it is restored. Your documents are not part of a snapshot.
- **One archive can now span several folders.** In Settings, **Archive folders**, **Add
  folder** joins a further folder (for example on an external disk or a cloud drive) under
  a label you choose. Browse, search, tags, collections and Maintenance see one combined
  archive, and dam refuses a folder that overlaps another folder of any archive. **Detach**
  takes a folder out without touching the disk (its notes and tags are kept, and **Attach
  again** brings them back). Ticking **Also forget** (or **Forget** on a detached folder)
  also drops its files' tags, notes and collection places and removes the folder from the
  list, so its label can be used again.
  - **An unplugged disk keeps its files in the index.** A folder that is not connected shows
    "Not connected" in Browse and the file view, its files stay in search and collections
    with the same mark (find them with `is:disconnected`), and nothing is marked missing. dam checks about every
    30 seconds and picks the folder up again by itself. Changes to an unplugged folder are
    refused, and links in `##. Ongoing` and `##. Important` that lead into it are left alone.
  - **Each folder has its own `##. To Delete`**, because a file cannot be renamed onto
    another disk.
  - **Moving files to a folder on another disk** (drag, Move to…, Restore) copies each file,
    checks the copy against the original (size and content), and only then moves the
    original to the To Delete of its own folder: nothing is deleted. Tags, notes,
    collections, tray items and locks follow the file. The preview says how many files are
    copied, how big they are and how many are in the cloud only (downloaded first). The
    move runs in the background with a progress dialog you can hide; **Stop** finishes the
    file in hand, so every file is either moved or untouched. **Undo** puts the originals
    back and moves the copies to To Delete. Whole folders cannot be moved yet. The amount
    copied moves along within a large file too, and a failed move says why it failed. A
    name too long for the temporary copy name is refused in the preview, not half way.
    Maintenance has a new check, **Unfinished copies**, that lists the `.dam-copy-` files a
    failed or stopped move left, for you to remove.
  - **Change label** (Settings, Archive folders) renames an extra folder's label. Every
    path dam keeps under it changes with it: the index, the history (earlier changes can
    still be undone), protected folders, folders kept from AI and the `folder` values in
    your rules and filing codes, which are edited in place so your comments stay. Nothing on the disk
    changes, and a snapshot is taken first. If dam is stopped half way (a crash or a power
    cut), it finishes the change the next time it opens the archive.
  - Maintenance marks links into an unplugged or detached folder ("Folder not connected",
    "Folder detached") and lists a folder in the main folder that has the same name as an
    archive folder.
  - **Manage archives** lists each archive's extra folders under its archive folder, each
    with its own **Show in Finder** (or Explorer); a detached one is marked "(detached)".
- **Maintenance screen** (sidebar, Archive, next to Activity) with checks you start
  yourself; nothing runs by itself or in the background, each shows its progress, can be
  stopped, and ends in a list you act on through the usual preview and Undo.
  - **Duplicates:** finds files with the same content. It says first how many files it will
    read and how big they are (with a warning that files kept online-only in Google Drive
    are downloaded), reads only files that share a size with another, and does not read a
    file again once it has been read. In each group you pick the copy to keep (the
    suggestion is a numbered folder before the Inbox, then the oldest) and, for each other
    copy, whether to leave it, move it to To Delete, or replace it with a link to the kept
    copy (icons next to the copy; To Delete to begin with). **Apply** does a group, or all
    ticked groups at once. One preview, one Undo (which removes the links and brings the
    copies back). Tags, collections, star, notes, checklist entries, tray items and From and
    For of the removed copies can be added to the kept one (ticked by default, listed in
    the preview, nothing overwritten). A copy marked Important or locked is never removed.
    Files with the same name but different content are listed as probably versions, for
    review only, with Show in Browse and a side-by-side compare.
  - **Empty folders**, **broken links**, **collection members and tray files that are gone
    or in To Delete**, **file names without the `YYYYMMDD_` prefix** (with a suggested name
    and the normal previewed rename) and **files waiting in To Delete** longer than a number
    of days you choose. dam still never empties To Delete. The empty-folder check leaves
    out the folders the archive is set up with, such as the filing code folders in
    `##. Organize`.
  - Duplicates show each copy's folder with its details under it, and its name only where
    it differs.
  - Collections and trays show where a gone file was last seen instead of an internal id,
    say what each entry means, and offer **Take out** for a gone file in a collection.
  - **Ignore** an entry (a duplicate group, a name used by different files, an empty
    folder, a broken link, a collection or tray entry, a file name) to leave it out of
    later results. Each card lists what it ignores, with **Stop ignoring**. An ignored
    duplicate group comes back when a new copy turns up.
  - Each check's card folds to one line (Collapse all and Expand all in the toolbar,
    remembered in this browser). The reset icon at the top right of each card forgets that
    check's result, and **Reset all** in the toolbar every result, without changing the
    archive.
- **Move, Link or Copy when you drop files on a folder in Browse.** The confirm that
  appears after a drop now has the three ways side by side: **Move** (still the default),
  **Link** (a shortcut in that folder that opens the file, which stays where it is) and
  **Copy** (marked "not recommended: makes a duplicate"). Holding Option (Alt) while
  dropping starts with Copy, as in Finder. Each one is previewed and has Undo: Undo of a
  Link removes the shortcut, Undo of a Copy moves the copy to To Delete. Dropping a file on
  its own folder says "Already in this folder" (Copy works with Option and gets a number).
  On Windows without Developer Mode, Link is off with a message.
- **Rows in `##. Ongoing`, `##. Important` and `##. To Delete` can be dragged.** Dragging an
  Ongoing row moves the real file (the confirm says where it is now and where it goes) and
  its collections keep it; Link and Copy use the original. An Important row can be linked
  or copied, but not moved ("This file is marked Important; unmark it first"). A row from
  To Delete dropped on a folder restores it there, with a preview and Undo.
- **Dropping files on a collection's folder in `##. Ongoing` adds them to that collection**
  (with Undo). Dropping on `##. Ongoing` itself says to drop on a collection's folder.
- **A refused drop now says why.** While you drag, a folder or pane that cannot take the
  files shows the reason on itself, and dropping there anyway shows it as a message
  instead of doing nothing. This also covers a folder dragged onto a folder and a drop on
  search results.

- **Restore from To Delete.** Select one or several files in `##. To Delete` and choose
  **Restore** in the toolbar (or the two buttons in the file's panel): **Restore to where
  it was** puts them back at the path they were marked at, **Restore to Inbox** puts
  them in the inbox. A folder marked for deletion can be restored too, from its
  right-click menu or its panel. It is a normal batch: the preview lists what happens,
  including a folder that is gone and is made again and a name that is taken (the file
  gets a number), you confirm, and Activity shows "Restored 3 files from To Delete" with
  Undo, which puts them back in To Delete.
- Search filters. Beside words, the search box in Browse (and Today's Search card) takes
  `name:` (file names only, with `*` and `?`), `in:` (a folder and below), `tag:`,
  `collection:` (with the collections inside it), `from:` and `for:`, `type:` (an
  extension or a group such as `image`, `doc`, `sheet`), `date:`, `before:` and `after:`
  (a year, month or day), `tray:` and `is:` (`starred`, `important`, `locked`, `todo`,
  `note`, `summary`). A `-` in front leaves out what matches (`-tag:paid`), values with
  spaces go in quotes, and filters combine with each other and with words. Typing the
  start of a name offers it (`col` gives `collection:`) and then its values; each finished
  filter becomes a chip in the row under the toolbar. A **?** next to the box lists every
  filter with an example you can click, and the new Searching section of the guide
  explains them. A search with only filters lists the matching files.
- Search results in Browse follow the **Folders / Files** switch. Folders groups the
  results under their folders (a header with the path and the number of matches, in the
  order of the folder tree, each foldable; clicking the folder name opens it and ends the
  search). Files stays the flat list.
- Tag filters now sit in their own row under the pane's toolbar instead of inside the
  search box, with **+ Tag** to add another tag from suggestions. With two or more tags an
  **All / Any** switch chooses between files that have every tag (the default) and files
  that have at least one. The address keeps `tag_mode=any` for the second case. The whole
  search, words and filters, is in the address as `?q=`, so Back and a copied link bring
  it back (old links with `?tag=` still work).
- A tray item shows the collections its file is in as badges (the x takes the file out)
  and has **Add to collection...**, as Browse does.
- Tray list rows show what an item has as small icons before the date: a larger pencil
  for a note, a checklist icon with the number of open to-dos (hover for "2 of 5 to-dos
  open"), and a sparkle for an AI summary or a text icon for a summary you wrote.
- Files on an item: each file tab has a small **×** (on hover or focus) that takes the
  file off the item, with an Undo that puts it back in the same place. It replaces the
  icon in the action row. **Add another file…** now searches the whole archive as you type
  (with each file's path) or lets you browse folders, with arrow keys and Enter, and shows
  files that are already on the item instead of adding them twice.
- Drag an item onto another in a tray list to merge them: after a question, its files,
  notes and checklist are added to the other item and it is removed. Undo restores both.
  You can also drag a file from Browse or the search results onto an item in the list or
  onto the open item to attach it. No file is moved or renamed.
- A rule can now add the document to collections. The rule sheet has an **Add to
  collection** field under Folder, with the same picker as the Inbox ("…" opens the
  collections as a tree). When the rule matches, the Inbox card starts with those
  collections in "Also add to collection", like tags; you can change them before
  filing. In a rule file this is `then.collections`; files without it load as before.
  The rule test does not compare collections.
- The Folder field of the rule sheet has a "…" button that opens the folder browser and
  puts the path you pick in the field. Patterns such as `{person}` and `{year}` can still
  be typed.
- You can change the order of your collections. Drag a collection onto another one in the
  sidebar or on the Collections page: the top third of a row puts it before, the bottom
  third after (a line shows where), the middle third inside it (the row is highlighted).
  Dropping beside a row of another level also moves it to that level, so a nested
  collection can be dragged back out; dropping on the Collections heading moves it to the
  top level. Alt+Up, Alt+Down and Alt+Left, or Move up, Move down and Move out one level
  in the right-click menu or the ... menu, do the same from the keyboard. Important and
  Starred always stay on top. Collections you had keep their A to Z order until you change
  it; new ones go last.

- Clicking a file name in the Starred card on Today opens Browse in the folder the file
  sits in, with the file selected and previewed. On a collection's own page, Starred and
  Important included, a click selects the file there, and Show in folder in the file's
  panel opens it in Browse.

- A lock on files, a safety catch against slips. A locked file can still be viewed, tagged
  and described, but it cannot be renamed, moved (also by drag and drop, Move to… or Back
  to inbox), filed from the Inbox or moved to To Delete. Files marked Important are always
  locked; you can lock any other file with **Lock** next to its name. **Unlock** asks
  **For now** or **For good**. An Important file can only be unlocked for now. Unlocking
  for now lasts until you leave the file (select another, close the panel, go to another
  page or reload), and the details say "Unlocked until you leave this file" with **Lock
  again**. A lock icon shows on locked files in Browse, the Inbox, trays and collections.
  A change that includes a locked file is refused as a whole, naming the file. dam itself
  enforces the lock, so no screen or script can get around it, and no unlock survives a
  restart.
- Search by tag. In Browse, type `tag:medical` (or `tag:"tax return"`) and a space, or pick
  a tag from the suggestions, and it becomes a chip you can remove. Files must have every
  chip, and words work beside them. Today has a new **Search** card that opens Browse with
  what you typed.
- A **Tags** screen with every tag and its file count, a filter box, and menus to create,
  rename, merge, delete and pin tags and to move them into groups (one level, for
  arranging only). Merging and deleting say what happens first, and every change has Undo.
- A **Tags** section in the sidebar with your pinned tags first, then the tags used most
  lately, eight at most; it folds like the other sections.

- The rule test now says on its own line whether the rule matches the document it is made
  from ("This rule matches this document", or "does not match" with the reason, such as
  "no word found in the area" or "the picture in the area scores 0.71, needs 0.85"). The
  document is no longer counted among the documents you filed before or the inbox
  documents, and is left out of the lists and scores. The line updates as you edit the
  rule. Rules opened from Settings have no such line.

- Each area of a rule now says how its words match: **Starts a word**, **Whole word** or
  **Anywhere**. New areas start on Starts a word, so "kela" finds Kela, Kelan and Kelalta
  and "vakuutus" finds Vakuutuskirja, but neither finds a word that only contains it, such
  as Henkivakuutus. Whole word finds "Kela" and not "Kelan". Rules you already have keep
  matching anywhere until you change it. Changing the choice tests the rule again.
- The rule sheet has a **For** row. It says who the address area found on the document the
  rule is made from, lets you pick **Anyone** or **Only for** one of your people, and has
  **Use the person in the folder**, which puts `{person}` in the Folder field and shows
  where this letter would go.
- A box you draw that holds no text now switches to Picture by itself. You can switch it
  back to Words. A box over blank paper, with neither text nor a picture, says so instead
  of becoming a picture area.

- Every document in the test result of a rule is a button that opens it in the preview with
  the rule's areas drawn on its first page, and for a picture area the place where it fits best
  and its score. In any preview with the box tool, picture rules that did not match are
  drawn dashed with the score they got on that document, or the reason there is none, so you
  can find out why a rule found nothing.
- When a test has documents whose page 1 is not read yet, **Read page 1 of these N now**
  reads exactly those first, at full speed (still one at a time, and each read still has its
  time limit). The test picks them up as they are read.
- Page 1 of PDFs that have a text layer is read much faster than the indexer's 30 files a
  minute (300 a minute unless you choose another speed in Settings → Indexing or on the
  Index sheet, **Page 1 reading speed**): it needs no OCR. Scans, photos and any read that
  is slow, such as a Google Drive file that has to be downloaded first, keep the indexer's
  pace. The Index sheet's estimate of the time left now adds the two ("about 18 min left
  (5 000 PDFs with text at 300 a minute, 30 scans and photos at 30 a minute)"). Settings has
  a new section, Indexing, with this speed and the switch for reading older documents.
- The test of a rule looks at the likely documents first, so real matches show up early
  instead of in folder order: the documents you set as from the rule's sender, then the
  documents in the same folder as the one you drew the areas on, then (for a picture
  area) the rest by how much their first page looks like the picture, using tiny
  grayscale thumbnails of the page 1 pictures that dam keeps in one file in the cache
  folder (`page1-thumbs.npz`; it can be rebuilt any time). The order only changes when
  things show up: the counts are the same as in any other order. On a test archive of
  11 000 files, the first five matches of a rule with a word area and a picture came after
  205 documents instead of 8 243. "Test the rest" goes on in the same order.
- The test of a rule runs in the background and fills in as it goes, instead of one
  request that gives up after five seconds. The sheet says "Checked 1 240 of 10 875
  documents…" with a **Stop** button, shows the matches found so far, and goes on until
  every document is looked at. It ends when you stop it, change the rule or close the
  sheet. When all documents are looked at and some still wait for page 1 to be read, it
  says so and looks at them again as they are read. The test only reads the index and the
  cache; it changes nothing. (The old **Test the rest** button is gone: the test no longer
  needs it.)
- The Index sheet shows how far reading page 1 has come, how many documents wait because
  page 1 cannot be read now and why, the switch for reading older documents in the
  background, and an estimate of the time left. The status line at the foot of the sidebar
  says "page 1 read 1 240 of 10 875" until it is complete.
- Rules can recognise a picture, such as a logo that has no text. In Draw a box, choose
  **Match the picture in this area**; the rule sheet shows the picture and a **Match
  needed** slider, and the test lists how well the documents it matched and the ones it
  did not matched the picture, so you can see how far apart they are. It finds the logo
  on a rescan that is shifted, a little bigger or smaller, lighter or darker, noisy or
  slightly crooked. Page 1 pictures are kept as small grayscale files in the cache
  folder, never in the archive; the picture of an area is kept with your rules, in
  `config/rules/areas`. Moving a picture area cuts it again from the document you moved
  it on. Settings lists picture files that no rule uses any more, and **Move N unused
  pictures to To Delete** puts them in `##. To Delete` as `dam rule picture <name>.png`,
  after a preview, with Undo (it puts them back, and refuses if the name is taken again).
  Only pictures no rule uses can be moved. If your rules folder and your archive are on
  different disks, dam copies each picture into To Delete, checks the copy, and only then
  removes its own copy from the rules folder (these are dam's own files, not your
  documents); if anything fails, both stay. Undo across disks copies the picture back and
  leaves the one in To Delete. dam never deletes anything else. The small page 1
  pictures in the cache folder are dam's own temporary files: once after the first scan at
  startup dam removes the ones that no indexed file matches any more. A picture area must
  be at least 1% of the page wide and high; smaller ones are refused.
- dam now keeps where each word of page 1 sits, not only each line. A box drawn tightly
  around one word lists only that word, and a rule word only counts when it is among the
  words inside the box (a name of two words matches when both are inside). Documents read
  before this keep matching by whole lines until their content changes; dam does not
  re-read them on its own. For scans read by Apple Vision the position of a word inside a
  line is an estimate.
- Draw a box now works in every preview of a PDF or image: Quick Look, the document
  window, a collection's file panel, a link's target and the item screen, as well as the
  Inbox and Browse.
- A rule you make from boxes has an optional **From (sender)** field in the rule sheet,
  filled in from the document's own From when it has one.
- A rule can need several areas of page 1, such as "Pohjola in the letterhead" and
  "vakuutuskirja in the title", so each kind of letter from a sender files to its own
  place. In Draw a box, every box you draw is kept and numbered and you draw the next;
  the rule sheet shows each area as its own group of words, and a rule made from boxes is
  saved directly above the learned rule that matches the document already.
- You can see why a document matched: **Show areas** in the preview draws the areas of
  every rule that matched, the lines that matched in them, the address area and the line
  where the person was found. Test a document draws the areas of rules that did not
  match as dashed outlines with the reason.
- You can change an area after it is saved: select it on page 1, drag it or its handles,
  and the rule sheet opens with the test showing how the rule did before and after. The
  address area works the same way, and Settings → Filing rules shows a rule's areas on a
  sample page where they can be dragged too.
- Rules that match by where text sits on page 1: draw a box on page 1 of a document in
  the preview (Draw a box) and make a rule from it, such as "Pohjola in the letterhead
  means a letter from Pohjola". A word only counts when it is inside the area, so a
  bill that merely mentions Pohjola no longer matches. The replay shows how many past
  documents could not be checked yet, and reads their page 1 first.
- Who a letter is for: list the people in your household in Settings → Filing rules,
  and dam finds them in the address area of page 1. Use `{person}` in a rule's folder or
  name to file per person. A letter to two people asks "For whom?". The address area
  can be drawn once for all letters, or per sender for letters with an unusual layout.
- From and For: say by hand who a document is from and who it is for, on the Inbox
  card, for an Inbox batch, or for a selection in Browse. What you set always wins over
  what dam detects, and a sender rule's replay shows how many of the documents you set
  as from that sender it finds, and which it misses.
- dam now keeps the position of the text on page 1 when it reads a document. Documents
  read before this update get theirs in the background, inbox first; Settings →
  Filing rules shows the progress and can pause it. Nothing in the archive changes.
- Learned filing rules: after you file a document by hand, dam can offer to make a rule
  from it (**Make a rule…**, or **Update rule** for a rule made in the app). Before you
  save, it replays the rule against the documents you filed before and shows how many
  would land exactly where they are and which would not. Each rule keeps a record of how
  often its suggestion was kept or changed, and one corrected in 2 of its last 5 filings
  is flagged. Settings → Filing rules lists every rule in the order it applies, lets you
  edit, add, delete and reorder them, test a document from the inbox, and switch the
  offer off. Rules made in the app are kept in `config/rules/learned.yaml`, read before
  the other rule files. Nothing is filed without your confirm.
- Settings → Appearance: choose Light, Dark, or Auto to follow the system setting. It
  applies at once, to every archive, and is remembered by this browser.
- Filing codes: drop files into a code's folder in the inbox (To pay, To action, To
  read, Follow-up, File as suggested, or your own) and file them all at once with File N
  marked. A code is a short letter or number from your own table that fills in the
  tray, folder, name pattern, tags and collections. Five come with dam (A, P, R, F and
  D for "file as suggested": already handled, file it where dam suggests, in no tray).
  Edit them in Settings → Filing codes, with a warning when two codes are easy to
  confuse if you write codes by hand. The table is kept in `config/filing_codes.yaml`;
  comments written in that file by hand are not kept when you save from the app.
- Inbox folders for filing codes: Settings → Filing codes → Create inbox folders makes
  the missing ones in `##. Organize`, after a preview and with Undo. Files directly in a
  code's folder show in the Inbox with that code, and filing rules for the inbox
  (`folder_is: "##. Organize"`) apply to them too. Inbox subfolders that are no code's
  folder are listed in Settings. Existing `##. Organize` subfolders named "To pay",
  "To action", "To read", "Follow-up" or "File as suggested" become inbox folders after
  the update, so the files directly in them now show in the Inbox.
- QR stickers for filing codes: a sticker on page 1 of a scan gives the file its code,
  on every platform. Other QR codes (on invoices, letters) are ignored, and a sticker
  keeps working when you change what its code does. The ★ and ! tick boxes on a sticker
  set Star when filed and Mark Important when filed in the Inbox form; a box that cannot
  be read clearly is pointed out.
- Settings → Print stickers: pick codes and how many of each, a label sheet (Avery
  Zweckform L7651, plain paper with cut lines, or your own sizes in mm, saved) and the
  first label to use, then open the sheet in a new tab and print it at 100 %. Tick
  boxes are on by default, and labels can be left blank to write on. Test print draws
  only the label outlines, to check the fit against a label sheet first.
- File N marked, in the Inbox toolbar and on Today: one row per coded file with the
  codes found (folder, sticker) and exactly what filing will do. Rows that need input,
  whose codes disagree or whose tick box is unclear start unticked and say why; a row
  that needs input is fixed in the form. File files the ticked rows as one batch with
  one Undo. "Reading filing codes…" shows next to it while new scans are still read for
  stickers.
- Browse search results have the Folder, Date and Size columns of the Files view and can
  be sorted by any of them (up to 500 matches); a third click on a column goes back to
  best match first.
- Browse: the search scope sits beside the search box, so you can choose before typing
  whether to search the open folder (with its subfolders) or the whole archive.
- Drop files or folders from Finder (or Explorer) on the Inbox list to copy them into the
  inbox, as Choose files… does. A folder's files land side by side, hidden files are left
  out, and one drop takes at most 100 files.
- Activity → AI lists the excluded folders (never sent to AI) and lets you add or remove
  them, with a folder picker; a folder not in the archive is marked. The change applies
  at once and is saved in settings.yaml. Removing one asks first, since its documents
  can then be sent.
- Help in the sidebar: the user guide inside the app, with its contents alongside, so you
  can jump to any section. It works offline.
- Activity: search, filters and paging (server-side), with the filter bar kept in the URL.
- An Index sheet (opened from the status line) with totals per state and the files that
  could not be read; the status line now says "searchable", "waiting" and "not readable".
- Text readers for `.xlsx`/`.xlsm`/`.xls`, `.pptx`, `.doc`/`.dot`/`.dotx`/`.docm`/`.odt`/
  `.html`/`.webarchive` (macOS only, through `textutil`) and Pages, Numbers and Keynote
  files (their preview, with OCR where an engine is available). Migration 0025 queues
  files of these types that were marked unsupported once more. New dependencies:
  `openpyxl`, `xlrd`, `python-pptx`.
- A filed file's name, folder and tags are edited in place (rename, move, tag chips and
  Ask AI chips), replacing the Edit details dialog.
- Browse: select all, and batch star and Important.
- Folders join collections from Browse: a selected folder shows its collections and Add
  to collection, and a folder can be dragged onto a collection in the sidebar. A folder
  in a collection brings everything in it, also files put in it later. Folders in
  ##. To Delete, ##. Ongoing and ##. Important cannot be added, and a dragged folder is
  only ever taken by a collection (never moved or put in a tray).
- A × on a file's collection badges (in Browse and in a collection) takes the file out of
  that collection, with Undo (back into its group too). Only where the file is itself a
  member of an open collection; ★ Starred and ! Important keep their toggles.
- A Trays page: the sidebar's Trays caption now lists every tray with its open, overdue
  and total figures, as Collections does, instead of opening the first tray.
- A search scope bar, a tray menu ("Put in tray"), and a collection browser.
- New folder in the folder picker.
- Folder members expand in a collection.
- Convert Ongoing to inbox; Important folders of shortcuts need no archive folder; Undo on
  converted cards.
- Resizable list/detail split on Trays, Inbox and collections.
- New folder makes the folder on disk at once, listed in Browse straight away, as its own
  change in Activity; undo removes it while it is empty. In the folder picker too.
- Browse: a New folder button in the toolbar (⇧⌘N, Ctrl+Shift+N elsewhere) with a name row
  at the top of the list.
- Browse: a "Collection" menu (a tree of the open collections, with ★ Ongoing and
  ! Important) replaces the filter icon; a folder member brings its contents at any depth.

- Tag suggestions: the tag field lists the tags already in use that start with what you
  type (most used first), with arrow keys, Enter and Esc. New `GET /api/tags`.
- A collection's selected file shows a multi-page PDF one page at a time, with Previous
  and Next page; a collection without groups but with two or more files hints at "New
  group".
- A new default tray, **Follow up**, for things you wait on from others (a delivery, a
  reply, a refund): an optional check date, who you wait on, and a plain "Done" to finish. Its
  items without a date have no reminders. A default tray file added in a later version is
  copied into an existing install once; a tray file you deleted stays deleted.
- Ask: **Save to notes…** under an answer adds the question, answer, date and sources to
  the note of the source files you tick, below any note they have. New
  `POST /api/notes/{kind}/{target}/append`.
- Tray items: "Add file" in the list column puts a file you search for in the tray as a
  new item; "Add another file…" under an item's title attaches a file to that item.
- Activity: creating a folder is a kind of change of its own, "New folders".

- A file lives in one tray: putting a file that has an open item in another tray into a
  tray moves that item (history says "Moved from … to …", Undo moves it back) instead of
  making a second one. The item has a **Move to tray** menu. New
  `POST /api/items/quick` fields `moved` and `moved_from`, `POST /api/items/{id}/move` and
  `/undo-move`.
- **Remove from tray** on an item (and `⌫` on the selected row) deletes it, open or done,
  after a confirm; the files stay where they are. New `POST /api/items/{id}/remove`.
- Checklist rows: click the text to edit, drag by the grip or press Option-Up/Down to
  reorder, delete button on hover; the Edit and arrow buttons are gone.
- A **Starred** row under Important in the sidebar, with its count, opens the ★ Ongoing
  collection page (`/starred`). Inside the Starred card and page the ★ is no longer
  repeated on every row (the ! stays), and likewise the ! inside the Important page.
- Today: the cards' ⋯ menus are gone. Reorder by dragging or with ⌥↑ / ⌥↓ on a card's
  header (announced to screen readers); **Reset layout** is a button under the date.
- Today's tray rows (all of them, also items due later) have a round checkbox before the
  title that marks the item done at once with the done fields' defaults, with Undo. A
  done field that is required and has no default opens its small form.
- A dated tray item shows its date field, urgency tag and Mark done on one row; the
  separate read-only date line is gone.
- Activity cards are collapsible (collapsed by default), with Expand all / Collapse all
  remembered per browser; a search shows them open.

### Changed

- **A smaller database.** The search index no longer keeps its own copy of every file's
  text: it reads the text dam already stores (migration 0044). Page-1 layouts are stored
  compressed (0045). After the update dam compacts the database once, when the disk has room
  for it, so the space is given back. On an archive of about 12,000 files the database went
  from 874 MB to 517 MB, with the same search results. The update takes about a minute on a
  database that size, and the usual copy is written next to it first.

- **The New look is the default.** dam opens in the New look. Classic is still there, in
  Settings, Appearance (and Ctrl+Alt+L), for now; the Look switch at the bottom of the
  sidebar is gone. If you chose Classic before, dam opens in the New look once: choose
  Classic again in Settings and it stays.
- **README screenshots in the New look**, with two of Relatives: the file panel's list and
  the Show connections window.
- **Finland-specific detection in its own pack (no change in behaviour).** The Finnish
  reference number, the address area of Finnish letters and the Finnish, English and Swedish
  label words and stopwords now live in country and language packs, the first step towards
  switching them per country. The README has a new section, Countries and languages, that
  lists what is country-specific today.
- **Browse's panes have their own controls (New look).** **Split** in the header opens the
  second pane; in two panes the first pane's bar has a **Swap** button and the second's an
  **X** that goes back to one pane (the One pane / Two panes switch and the Swap panes button
  are gone). Swap trades what the two panes show and keeps you on the side you were on.
  **New folder** is an icon in the pane it makes the folder in. The search box is wider and
  ends where the panes end, so it no longer reaches over the details panel. **This folder**
  has Date and Size columns and sorts by Name, Date or Size like All files below, with the
  folders first.
- **Browse has no Collection filter any more.** To see a collection's files, search for
  `collection:"House sale"` (add `in:"50. Medical"` to stay in one folder). An old link with
  a collection filter opens the folder unfiltered.
- **People settings explain how names are found.** Settings → Filing rules → People now
  says that each line is looked for anywhere in the address area, so a short line such as a
  first name also finds longer names that contain it, and gives examples of lines to write
  (full name, with a middle name, and surname first). An empty row shows example lines. The
  save button is now "Save people and address area", since it saves both.
- **The search palette no longer lists screens** (Today, Inbox, Settings and so on). It finds
  files, folders, collections, trays and tags. This applies to both looks.
- **The New look has no Search card on Today** (the palette and Browse's search box do that
  job). Classic keeps it. A layout you saved with it loses its place quietly.
- **New look, Browse.** A path too long for its pane now folds its parent folders into one
  **...** menu ("... > Parent > Current"); each folder in the menu opens that folder, and
  accepts a drop like the path does. The details panel now stays beside the list in a
  window down to about 1000 px wide (it used to leave at 1350 px or so): it gives way only
  when the list would get less than 420 px or the panel less than 340 px.
- **New look, narrow window.** In the icon rail the status line is a dot; hovering it now
  shows the whole line ("7 in inbox, 15 searchable") as a tooltip.
- **Large folders scroll smoothly in Browse.** A folder, Files view or search with
  hundreds or thousands of entries now builds only the rows near what you see, so
  opening and scrolling it stays quick. Keys, selection (also ⇧-click across rows out of
  view), Go to target, Quick Look and dragging work as before.
- **dam needs Python 3.14 or newer.** It never ran on 3.13 (the code relies on how 3.14
  reads type hints), so the stated minimum now says so. `uv` installs the right Python
  by itself.
- **Browse and the status bar stay fast on large archives.** Opening a folder in
  Browse reads only that folder's entries instead of going through every file in the
  archive (about 30 ms down to under 1 ms for a folder in an archive of 200,000 files).
  The status bar, which checks every five seconds, now reuses its counts until a file
  actually changes, so an idle app no longer counts the whole archive each time. The
  app also loads less up front: the code for Help is fetched only when Help opens.
- **Faster indexing and folder moves on large archives.** Updating the search index for
  one file no longer reads the whole index, so the first indexing of a large archive
  and moving a whole folder are much faster (a folder of 300 files in an archive of
  50,000 now takes well under a second instead of about 16 seconds). The status check
  for interrupted changes is cheaper too. The first start after the update maps the
  existing search index once, which takes about a second for 50,000 files.
- **Filing and moves no longer rescan the whole archive.** Filing a document from the
  inbox into another folder, or moving files between folders or disks, used to make the
  folder watcher scan every archive folder, including slow USB and network disks, and
  other changes waited while it ran. The watcher now looks only at the files and folders
  that changed, and skips the changes dam made and indexed itself. Changes made outside
  dam at the same time are still picked up.
- **The Inbox opens and refreshes faster with many files.** dam reads what each card
  needs for all inbox files at once, and remembers where similar filed documents live
  until a file is indexed, filed or moved, instead of searching the whole archive again
  for every card each time the list loads (100 inbox files: under 0.1 seconds instead of
  about 1.7). While several cards wait for page 1 to be read, the list reloads at most
  once every 2 seconds, not once for each waiting card. Suggestions still change as soon
  as a rule, a document's text or its page 1 does.
- **Inbox and Maintenance tidied.** The Inbox review card no longer repeats the inbox
  folder's name under the file's name; it names only a folder inside the inbox (such
  as a code's folder). In Maintenance, **Show in Browse** is an icon button (the
  Browse icon, with a tooltip), and a group's **Apply…** button lines up with the text
  beside it.
- **The Inbox list shows each file's own name.** The name dam suggests is on the line
  under it, marked "Suggested:", so a file no longer looks renamed before it is filed.
- **Planned changes** (the Inbox's Preview) has a border, an × to close it and its own
  **File it** button.
- **Messages with buttons** (such as "Filed as …" with Undo and Make a rule…) put the
  text on top, at full width, and the buttons under it, so a long path stays readable.
- **Snapshots** have tooltips on Import, Export and Restore (a snapshot that cannot be
  restored says why), and the help says that Export only copies the file, so copying it
  from the snapshots folder yourself works too.
- **Previews list a new folder structure as one step.** When a change needs several
  missing folders, one inside the other (such as the same folder path in To Delete), the
  preview shows one "New folders" line with the deepest folder and how many are made,
  instead of a step per folder.
- **Trays and collections:** the list buttons in the header (Add file, Open and Done; the
  collection's folder and share buttons) sit at the right edge of the list column, over
  the list they act on, instead of right after the title.
- **Undo may now remove a shortcut dam made anywhere in the archive**, not only in
  `##. Ongoing` and `##. Important`. It applies to the shortcut a Link drop made, only
  while it is still a shortcut pointing at the same file. It never removes a regular
  file, a folder or a shortcut you made yourself.
- Dropping files on `##. To Delete` now says "use Mark for deletion", and dropping on
  `##. Important` is refused.

- Files in `##. To Delete` are read-only. Starring, marking Important, putting in a tray,
  adding to a collection, tags, From and For, the summary and the notes are all off for
  them in Browse, with "Marked for deletion: restore it first" as the reason, and the app
  refuses the same changes if they are asked for another way. Their tags, collections,
  notes and tray items are kept, so a restored file comes back with them.
- The search filter `is:locked` now finds only the files you locked yourself. Important
  files are always locked, but you find them with `is:important`.
- The Browse header no longer spans the whole window, and the trays have the same header.
  The left part is for the list: in Browse the
  **Folder / Archive** switch, the search and the **New folder** and two-panes buttons, in a tray its name, count, **Add file** and **Open / Done**. The right part,
  over the file, is one group of icon buttons for the file actions, the same in both and
  in the same order: **Put in tray** (a menu of the trays, **Move to tray** inside a
  tray), **Remove from tray** (in a tray), **Back to inbox** (in a tray it moves the shown file; the item stays), **Move to…**, **From…**,
  **For…**, **Ask AI**, **Star**, **Important**, **Restore** (files in To Delete) and
  **Move to To Delete**. In Browse they act on the selected files, **Star** and
  **Important** also for a single file. The preview's toolbar keeps only the viewing
  tools (zoom, select box, open, show in Finder, open in window, Quick Look), and the
  Browse file panel no longer repeats **Put in tray** and **Back to inbox**. On a narrow
  window the list part takes the row and the file actions follow at the right.
- A collection (your own, **Important** and **Starred**) now has the same header: its
  name, subtitle and list buttons (**New group**, the folder button, **Export…**, **⋯**)
  at the left, and over the selected file one group of icon buttons, in Browse's order:
  **Put in tray**, **Remove from collection**, **Back to inbox**, **Move to…**, **From…**,
  **For…**, **Ask AI**, **Star**, **Important**, **Restore** (a file in To Delete) and
  **Move to To Delete**. Moves and Restore show their preview first and have Undo, as in
  Browse, and a moved file stays in the collection. **Remove from collection** sits where
  **Remove from tray** does in a tray. The file panel
  no longer repeats these buttons, and its toolbar keeps only the viewing tools. The group
  and **Show in folder** stay in the file panel.
- In a tray's header the name with its count, **Add file** and **Open / Done** now sit on
  one row at the left, level with the file buttons, instead of **Add file** and the
  switch on a second row at the right. They wrap only in a narrow window.
- Collections are now a chip field like tags, everywhere a file's collections are set:
  the file view in Browse, a collection and a tray, the Inbox card and batch ("Also add
  to collection"), the rule sheet and the filing codes. The collections show as chips
  (the x takes one out), matching collections are suggested as you type, and a name that
  is no collection yet is offered as **Create collection "name"**. The **...** button
  still opens the collection tree. On a file the change applies at once, with Undo in
  the toast (adding now has an Undo too); in the Inbox and in rules it is kept until
  filing or saving. This replaces the **Add to collection...** button and its box.
- Tag fields have a **...** button too. It lists every tag by group with its number of
  files, and a click adds the tag.

- The file view has one order in Browse, in a collection and in a tray: name and folder
  with the lock, tags, the collections the file is in, the summary, what is specific to
  that view (a tray's fields and Mark done, a collection's group and Remove, Browse's
  Put in tray), the preview, then notes, checklist and history. Tags and the summary used
  to be below the preview in Browse and above it in trays.
- On the Index page, reading page 1 is a row like the other totals ("Page 1, 8 914 of
  8 914"), with the time left while it runs and what waits. Its switch and speed are no
  longer repeated there; a link opens them in Settings, Indexing.
- The lock button next to a file name shows the file's state: a closed padlock while the
  file is locked (click to unlock), an open one while it is not (click to lock).
- Marking an item done (Mark done, Mark paid, and the "and file" button) now asks in a small
  popover under the button you pressed, instead of in a box further down the page. Enter
  confirms, Esc or a click outside cancels, and the focus goes back to the button.
- The header of a tray list has two rows: the tray name with its count on the first, and
  Add file with the Open / Done switch on the second, so the name and count are no longer
  cut off.
- The rule test explains why documents "could not be judged yet" instead of "Not
  checked yet": they are grouped by reason, and each group says what it means and what
  happens next (page 1 is read in the background, the address area does not say who the
  letter is for, no OCR engine, the file is missing, reading took too long). The line
  above says "2 documents could not be judged yet" rather than "Not tested yet".
- Rule sheet tidying: **Words match** sits next to the word box, the picture score has a
  small reset icon ("Use the default (0.85)") instead of a text link, "The document needs
  a word or the picture in every area" is a ? beside "When a document matches", **Use the
  person in the folder** sits on the Anyone / Only for row with a ? that says how the two
  relate, and areas are called "Words in area 1" and "Picture in area 2" (no more "of page
  1"). The message for a box with nothing in it now has its own line under the box.
- To rename a file, click its name (in Browse, a collection or an item);
  the separate pencil button is gone. The same goes for an item's title and a collection's
  name. The name takes the keyboard focus, so Enter or Space on it works too, and the
  rename is still previewed and can be undone.
- In the box panel, the choice between **Words** and **Picture** for each box is now a
  switch like the rule's "Anyone / Only for": the selected side is filled, so you can see
  which one is on.
- The rule sheet is split into **When a document matches** (the areas, From, For and More
  conditions) and **Then file it like this** (Folder, Name, Tags, Tray, Payee). Payee only
  shows when the chosen tray has a payee field, such as To pay, or when the rule already
  has a payee.
- The item view in the trays is tidier. The title is edited in the header: click it or the
  pencil beside it, press Enter or click away to save, Esc to cancel (an empty title is
  refused). The separate Title field is gone. The icon buttons (move to tray, remove from
  tray, ask AI, take the file off, move to To Delete) now sit at the right end of the same
  row as the date and **Mark done**, and wrap on a narrow window. **Quick Look** is now in
  the toolbar of the file preview, next to zoom and the star, and Space still opens it.
  The file's tags are shown right under the title.
- Summary, Checklist, Notes and History can be folded to their heading and a one-line hint
  (such as "2 of 5 done"). dam remembers each choice in this browser. This applies to
  tray items, collections and documents. The name of a collection is edited the same way
  in its header.

- The rule sheet is easier to read. The "Leave out" boxes are gone: an empty Folder, Name,
  Tags, Tray or Payee is one the rule does not set, and clearing a field never saves an
  empty pattern. The explanations (the From sender, the Folder and Name patterns, and the
  file name pattern, which is a regular expression with examples) are tooltips beside the
  labels. More conditions starts closed and a line beside it says what is set, such as
  "Only in the inbox". The test at the bottom has the heading "Test against your filed
  documents", and when no filed document matches it says so in plain words.
- Draw a box: every box you draw is kept at once, numbered Box 1, Box 2 and so on, and the
  panel "Boxes on page 1" lists each with the words found in it (or "No text found", or
  its picture) and its own x. There is no "Add another box" step any more. Each box has a
  **Words** or **Picture** choice. Esc drops the box you are dragging, then the last box,
  then closes the tool, and the panel's x now reads "Close and drop the boxes".
- "Sender…" in the box panel is now **Make a rule…**, because boxes can pick out the kind
  of letter as well as who it is from. "Address area for this sender" is now "Address area
  for this rule's letters". Both address choices show when exactly one box is drawn.
- Stray marks that OCR reads as one-letter words, like "•ö", are left out of the words a box
  lists and of the word chips in a new rule.

- The sidebar has Browse at the top, under Inbox, and Trays, Collections and Archive
  fold with a chevron beside their caption. A folded Trays still shows how many items
  are open, and the browser remembers which sections are folded.
- A filing code's empty Name pattern now shows `{doc_date:%Y%m%d}_{stem}` (the date, then
  the file's own name) as its example, which fits any code, not a sample sender.
- Settings has a row of sections at the top, grouped by what they apply to (this
  archive, or this browser), and shows one section at a time, each at its own address.
  Filing codes is now a short list, one line per code with its sticker and what it does;
  click a code to edit it. Unsaved changes get a bar at the bottom with Save and Discard,
  are kept when you leave Settings, and closing the window asks first. Print stickers
  opens as a sheet from Filing codes.
- Print stickers says how many labels fit on the chosen sheet and, with codes chosen,
  how many sheets they take and how many labels stay empty on the last one. Plain paper
  now shows its size in the sheet list (65 per sheet, like the Avery L7651).
- A filing code's Name is now called Name pattern, with an example and a line on what
  `{doc_date:%Y%m%d}`, `{year}` and `{stem}` do. A pattern that would give every file
  the same name is pointed out.
- Settings → Filing codes shows each code as a row: its sticker on the left as it
  prints (redrawn as you type the code or label), then Code and Label, Tray and Inbox
  folder, Folder and Collections, Name pattern and Tags, and Remove above File as
  suggested, which lines up with the Tags field. Collections are picked like folders, tags work as in the Inbox, and every
  field explains itself when you hold the pointer on it.
- Today's Starred card shows a file's buttons (Quick Look, Open, Show in Finder, Remove
  the star) only for the row under the pointer or with keyboard focus, so the list reads
  calmer. On touch screens they stay visible.
- Renaming works the same way everywhere, as in Finder: the name turns into a field in
  place, Enter saves, Esc cancels. A collection is renamed in its title (no separate
  form, and the ⋯ menu says Rename), an archive in Manage archives with a pencil button.
  A rename that changes a folder on disk still shows its preview first.
- A file's actions come in one order on every screen: view (Quick Look, Open, Show in
  Finder), then the star and Important, then Ask AI, and the To Delete bin last. Quick
  Look's Close button moved to the right end of its bar.
- Red is kept for the last step of a removal: the confirm button of Move to To Delete,
  Remove group and Forget archive. Menus no longer show red items.
- Ask AI on a single file is always the sparkle button with the same tooltip, also on
  Today's "Not recognised" list; Summarize with AI… carries the sparkle and an ellipsis
  because it opens the What will be sent sheet.
- Key hints under Browse, the Inbox and Trays look the same: arrows for moving, ↩ for
  Enter and one key for a shortcut (⌘↩).
- Tooltips on segmented choices (Folders/Files, This folder/Everywhere, the tray picker)
  now look like every other tooltip.
- The starred built-in collection is called "★ Starred" everywhere (the Browse collection
  filter, its page title, the collection picker and Convert Ongoing), matching the
  sidebar's Starred row. Its folder in `##. Ongoing` is unchanged.
- Collections and Activity: the toolbar's right-hand controls line up with the right edge
  of the list or timeline.
- Selecting a file in a collection shows the same panel as in Browse: the full preview,
  Put in tray, Add to collection, Back to inbox, the summary and the note, with the
  collection's own Group and Remove from collection added. The panel starts wider and can
  be dragged as wide as you like (the list keeps 320px). A link's bin and ★ / ! stay
  while its preview loads.
- A tray item's panel: Quick Look, Move to tray (now an icon) and Remove from tray sit
  together with the file's icons on its action row, instead of a Move to tray pull-down at
  the left and Quick Look in the header. Dragging the item onto a tray in the sidebar
  still moves it too.
- The user guide is rewritten for people using the app. Installing, the command line,
  config files and technical details moved to a new technical reference
  (`docs/reference.md`).
- Buttons follow one order and wording across the app: Cancel comes before Save in the
  detected-field editor and in Save to notes (which Esc now closes); "Don't offer these"
  stands at the left of the tray settings sheet; the Barcode and Export sheets close with
  Done; removing a star is "Remove the star" everywhere and unmarking is "Unmark
  Important"; tooltips show shortcuts the same way (Quick Look Space, ⇧⌘M); the Inbox and
  Quick Look say "files", not "documents"; the folder picker calls the deletion folder To
  Delete; the preview toggle on the review card has its own icon instead of the Quick Look
  eye.
- The item panel's title, fields and the done buttons ("Mark done", "Mark paid and file…") sit on one row that wraps only when the panel is narrow, in every tray; the title takes the spare width and a date's "in 3 days" tag follows the date.
- No more "needs a …" text for an empty required field on tray items (Today cards, the
  item's fields, the filing form). The tray list rows no longer show a file count.
- More space between the tag box and the Collections line in the file panel.
- Inbox: the tags field (review card and multi-file card) is the chip field with tag
  suggestions used on a filed file's details; Ask AI is the sparkle icon button; Preview,
  File it and File N have tooltips saying what they do.
- Tray items: the header shows the Quick Look eye button (tooltip "Quick Look Space")
  instead of a text link and key hint, and the "needs a due date" chip is gone from the
  tray list and the item header. Quick Look buttons on Today's Starred card and on
  Convert Ongoing also name Space.
- Ask AI is an icon button on each screen's action row (Browse, a collection's selected
  file, a tray item) instead of a text button beside the file name.
- A collection's selected file: Quick Look is an icon button; the built-in ★ Ongoing and
  ! Important no longer repeat the ★ / ! toggle as "Unstar" / "Remove from Important";
  the member list scrolls in its own box.
- Tray items: "Done" reads "Mark done" and "Done & file it…" reads "Done and file…"
  (shown only while a file of the item is in the inbox), both with tooltips; the Note
  button is gone; the selected file's buttons (Ask AI, Move to To Delete, "Take this file
  off the item") share the action row; one-file items no longer repeat the path above the
  file; a dated item (To action) leads with its title and date.
- A plan with a single step is shown as a sentence, not a numbered list.
- Text that is cut off shows in full on hover; folder paths are shortened in the middle,
  keeping the last folder.

### Fixed

- Undoing the conversion of an entry in `##. Ongoing` or `##. Important` no longer, on
  Linux, mistakes the restored link or folder for the app's own. The link could then be
  removed by the next sync, or the collection marked "changed outside the app". Linux
  file systems often give the restored entry the inode number of the one the undo removed,
  so the app now goes by what the undo itself removed.

- **Tooltips are never cut off (New look).** A tooltip next to a pane edge, such as the Quick
  Look eye at the right end of a Browse row, used to be hidden behind the neighbouring
  panel. Tooltips now show above everything, stay inside the window and wrap when long.
- **From and For line up (New look).** On the Inbox filing panel the labels and their
  values ("Who sent it?", "Who is it for?") sit on one baseline, both buttons are the same
  height, and a long name ends in an ellipsis inside its button.
- **Dark theme: text and numbers you could barely read.** In the New look, grey text on
  the open sidebar row, on grey tags and on the remove cross of a chip is a little lighter
  (it was just under the readable limit), the key hints and counts on a blue button or the
  chosen tray are no longer dimmed below it, and the numbers on the boxes you draw in
  "Draw a box" use dark ink on the light box colours (white on them was hard to read; in
  the light theme the orange box is a little darker for the same reason). In the Classic
  look the grey secondary text is lighter, the red of an overdue tag is a little lighter,
  and tags inside the orange "Needs attention" strip no longer draw their tint twice.

- **The New look's "Draw a box" panel no longer cuts off a box's message.** A box with
  nothing in it shows "There is nothing in that area" in full instead of being clipped at
  the bottom of its card.

- **Text no longer runs out of its box.** In the New look a checklist entry (on an item, a
  collection or a file) now wraps inside its column with the tick box beside its first
  line, instead of being cut at the edge; the figure in a Today tile scales down with its
  tile (a bill of a million euros no longer pokes out), the payee in Pay mode wraps, a
  long word in the rule sheet ends in "..." and a long tag or collection chip ends in
  "..." inside its field. In both looks a very long word in a collection's name or a file's
  key facts breaks instead of leaving its row, a long rule id and a long tag on a file row
  end in "...", and the code of a rule no longer spills into the next column. Also in the
  New look, the buttons beside a field (Mark done, Browse tags, the "?" next to a search
  box) now line up with the inputs and are as tall as they are.

- **A folder opened while typing a search stays open.** Opening a folder in Browse within
  a quarter second of typing in the search box could put you back in the folder you came
  from once the words reached the address.
- **A clear message when dam cannot be reached.** If dam has stopped, screens now say
  that dam is not running or cannot be reached, instead of the browser's "Failed to fetch".
- **Switching folders or searching quickly no longer leaves old work running.** A listing,
  search or preview you have moved away from is cancelled instead of finishing in the
  background.
- **Screen readers announce the folder tree.** Collection groups, folders and files are now
  a tree with levels and open or closed states.
- **The right file is moved when two names differ only in case.** On a case-sensitive
  disk (Linux, or a Mac disk formatted that way) a folder can hold both `report.pdf` and
  `Report.pdf`; a move or rename of one could pick the other. dam now takes the exact
  name first.
- **A change that could not be recorded now says so.** If the activity log could not be
  written right after a file was moved or renamed (the database busy, or its disk full),
  the batch failed with a bare error and nothing said the file had moved. It now stops
  there and says the change was made but not recorded, and to use **Run recovery**
  (`dam recover`) so it is recorded and can be undone.
- **New names that Windows or a cloud drive would refuse are refused.** Renaming,
  moving or copying a file to a name such as `CON.pdf` or `AUX.txt`, a name ending in a
  dot or a space, or one with `< > : " | ? *` or control characters now stops with a
  plain message on every platform, as New folder already did, because archives are
  often synced to Windows or a cloud drive. Files that already have such names still
  move and copy as before.
- **The database is backed up before it is updated.** When a new version of dam
  updates the layout of `dam.sqlite`, it first saves a copy next to it
  (`dam.sqlite.before-<old>-to-<new>.bak`). If the database still differs from what this
  version expects afterwards, dam says so once in its log and on the command line, and
  keeps working.
- **dam no longer takes another build's database for its own.** An earlier private
  build of dam uses the same data folder and numbers its database updates the same way,
  so dam could take that build's update 23 for its own, skip its own, and later fail
  (for example on Undo). The database now records which app it belongs to. A database
  without that record is checked once: if its tables are what this dam would have made,
  it is marked as this dam's and opens as before; if not, or if it belongs to another
  app, dam does not start and says which data folder it is and that another build of
  dam most likely made it. The refused database is left exactly as it is. A snapshot
  made by another build is refused the same way.
- **A large file moved to another disk no longer holds up the app.** While a move across
  disks copied a big file (to a USB or network disk, or a cloud-only file being
  downloaded), filing, other moves, undo and the folder watcher waited until that file was
  done, for minutes. They now go on while it is copied. The file is read once instead of
  twice, the progress bar moves from the start of the file, and closing the app ends the
  copy right away instead of after the file was first read through. If the file is
  changed or replaced while it is being copied, the copy is not given its name, the
  original stays where it was, and the unfinished copy is listed in Maintenance as
  before.
- **A `dam` command no longer changes an archive the app has open.** Commands that
  change the archive, its index or its settings (`dam scan`, `index`, `file`, `move`,
  `quarantine`, `add`, `undo`, `recover`, `init`, the stars and Important marks,
  `ongoing sync` and `ai --on`/`--off`) now refuse while the app has that
  archive open, and say on which port: do it in the app, or close the app first. Two
  such commands also wait for each other: the second says which one is running. The app
  likewise refuses to open an archive while such a command runs. Commands that only
  read (`inbox`, `search`, `activity`, dry runs and the listings) still work, and
  `dam archives list` shows an archive a command is busy with.
- **A change still being carried out is left alone.** Undo (from another tab, say) is
  refused until the change has finished, instead of reverting its first files while the
  rest still moved. The Recovery banner no longer shows for a file being moved right now
  (a long copy across disks), so Recover cannot mark it as needing a manual check. A
  snapshot restore, a new label for an archive folder, and detaching or forgetting one
  wait until the change has finished, so its history is not lost.
- **A file that gets its Google Drive id keeps its notes.** When Drive uploaded a file and
  dam picked up its id, the file kept its tags but lost its notes, checklist, collection
  and tray item places, lock, summary and fields. They now stay with it.
- **Forgetting an archive folder** now says how many files it forgets, counting those no
  longer on the disk (a detached folder used to show 0). Files of a main-folder entry with
  the same name as the forgotten label no longer drop out of the index until the next full
  scan, and detaching or forgetting waits at most about 10 seconds for background work to
  stop, instead of up to 30.
- When an extra folder is plugged in again, files dam could not read while it was away are
  read again at once, instead of after a wait of up to an hour.
- Opening a link that leads into a main-folder entry named like an archive folder now says
  why it is refused, instead of showing a path outside the archive.
- On Linux, an extra folder too big to watch (no inotify watches left) is tried again less
  and less often, instead of with a full recursive watch every 30 seconds.
- **A duplicate copied from an Important file can be linked or moved to To Delete.** A
  copy made from a file keeps that file's Google Drive id, so dam took the unlocked copy
  for the locked original and refused with "This file is locked". The lock check now
  goes by the file dam has indexed at that path.

- **A copy of a Google Drive file can be moved again.** Copying a file also copies its
  Drive id, and dam refused to move such a copy ("now has Drive id …, so it is not the
  file indexed there; scan and try again"), which a scan never cleared. This blocked
  Move, filing and the duplicate actions for copies. Such a copy can now be moved, and a
  later scan keeps the Drive id, with its tags and collections, on the original even when
  the copy moves to a place that sorts first, such as To Delete.
- In the sidebar's Tags section, only the tag Browse is filtering by is highlighted.
  Before, every tag looked selected while Browse was open.
- While you edit a rule, the test result still on screen was the one for the rule before
  your last change, with nothing to tell you, so it could show things like "person
  unknown" for a rule that no longer files by person. The sheet now says that the result
  is of the rule before your last change until the new test answers. A rule that names no
  person never lists documents as "person unknown" (covered by a test).
- After dam is updated and restarted, a normal refresh of the browser shows the new
  version. Before, the browser could keep showing the old one until a hard reload.
- Testing a rule with a word area is much faster. It folded the whole text of every
  document twice (once to pick the documents that need page 1, once to test them), one
  character at a time, so a long text cost milliseconds, and a rule that only looks at a
  picture folded it as well. The text is now folded once, only for a rule that has words,
  with a much faster fold that gives exactly the same result; a file that cannot have a
  page 1 is settled without its text; and a picture is blurred only where it is searched.
  On a test archive of 11 000 files (120 MB of text) a rule with a word area went from
  13.5 s to 1.2 s, a plain word rule from 7.5 s to 1.5 s, and a picture rule from 55 s to
  18 s. The log (`dam.log`) now has one line per test with the seconds each step took.
- The test of a picture rule no longer shows documents that did not match as if they were
  results. Documents are listed under **Matched**, and the ones that missed are listed
  under **Close, but not matched** only when the picture was the one thing that failed and
  the score was within 0.15 of what is needed. A document that has the word somewhere
  else on the page but not in your area is never listed with a picture score.
- The **Match needed** slider can now be set to 1.00 (it stopped at 0.99 because the
  value and the link beside it changed its length).
- Pictures are compared at full size with a lighter blur, so a block of small text is no
  longer taken for another block with other words in the same layout (0.89 before, 0.74
  now), and other logos on white score 0.63 or less. A rescan of a logo with a shift, a size
  change, noise, a darker copy or a 2 degree skew still scores 0.92 and over. Small text on
  a scan that is 2 degrees crooked scores about 0.82, so lower the slider a little for it.
- Draw a box no longer lists the lines next to the one you drew around: a box holds
  only the words inside it. A rule still finds its words when a copy is shifted by a few
  millimetres, but a line below no longer counts for the box. The box list and notes now
  sit below the page, so the page stays put while you draw more boxes.
- On Linux, an excluded AI folder typed in another case (`10. financial`) no longer
  shows as "not in the archive"; it is found as the exclusion itself finds it.
- Dropping a folder from Browse on a collection in the sidebar now adds it; the row lit up
  but the browser cancelled the drop.
- After adding a group to a collection, **New group** could not add another straight
  away: the click only saved the previous group's name. It now adds the next group.
- A tray date that is optional no longer makes Today call an item without one "undated".
- The "What will be sent" sheet now says what closing it does while the answer is on its
  way: it is still saved, and pressing the same button again shows it at no cost.
- Links and folders the app made in Google Drive are no longer flagged "looks different"
  after Drive re-writes them.
- Disabled buttons now say why on hover: Preview and File it in the Inbox, Done on a tray
  item, Add file on Trays, Preview on Convert Important, Forget… for your only archive and
  Undo in Activity. Before, the reason never showed.
- Esc while editing a group's summary cancels the edit; it used to save it.
- Taking a file off a tray item, and Remove from a tray in the Put in tray menu, now offer
  Undo in their message.
- On Windows and Linux the app no longer says "Finder": Show in Explorer, or Show in file
  manager.

### Security

- **Only your browser and dam commands can use the app's local server now.** Before,
  any program on the computer (another user's too) could read your documents from dam's
  local address.
  `dam serve` now opens the browser through a sign-in link that leaves a cookie in that
  browser, and the server answers only that browser (and `dam` commands). A page opened
  without signing in, such as an old bookmark in another browser, says how to open it:
  run `dam serve`, or `dam open` if dam is already running. With `--no-open` the sign-in
  link is printed instead.
- **Importing and restoring a snapshot checks more.** A snapshot file can come from
  anywhere, so dam now refuses one with entry names that would land outside its
  temporary folder on Windows (drive letters, `:` streams, device names such as `NUL`),
  one that would unpack to far more than it looks (more than 10,000 entries, more than
  16 GB, more than the free disk space, or an entry packed unusually small), and one
  whose database holds triggers, views or tables dam never makes, or does not match
  dam's own database layout (for example a snapshot from an older app that used the
  same version numbers). A restore now always keeps this archive's own folders, its
  protected paths and the folders never sent to AI; a snapshot can add protected paths
  or excluded folders but no longer remove them, or add a folder to the archive.
- **A crafted document can no longer take dam down.** A Word, Excel, PowerPoint, Pages,
  Numbers or Keynote file that would unpack to more than 512 MB, holds more than 10,000
  parts, or has a part packed unusually small is marked as unreadable instead of
  being read into memory. If reading a file still stops dam (for example it runs out of
  memory), that file is listed as an error on the next start and skipped, rather than
  stopping dam again on every start, until you retry it.
- **Open no longer hands web pages to the browser.** Open refuses `.html`, `.htm`,
  `.xhtml`, `.svg`, `.svgz`, `.xml`, `.webarchive`, `.mht` and `.mhtml` files from the
  archive, as their scripts would run in the browser; Show in Finder still works.
