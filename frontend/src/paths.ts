/**
 * Path helpers shared across the UI. All of them treat "/" as the only separator
 * (archive paths are relative and use "/"; for OS paths with "\" see FirstRun).
 */

/**
 * The last segment of a path. A path without "/" is returned unchanged; a trailing "/"
 * gives "" (it is not stripped); "" gives "".
 */
export const baseName = (path: string) => path.slice(path.lastIndexOf("/") + 1);

/**
 * The folder part of a path, without the trailing "/". A path without "/" has no
 * folder and gives "" (the top level); "a/b/" gives "a/b"; "/a" gives "".
 */
export const parentOf = (path: string) => (path.includes("/") ? path.slice(0, path.lastIndexOf("/")) : "");

/**
 * The lowercase extension of a path's last segment, or null when it has no ".".
 * Edge cases: a dotfile such as ".bashrc" gives "bashrc" (the dot is not special-cased),
 * a trailing dot as in "file." gives "", dots in folder names are ignored, and
 * "a.b/file" gives null.
 */
export const extOf = (path: string) => {
  const name = baseName(path);
  return name.includes(".") ? name.slice(name.lastIndexOf(".") + 1).toLowerCase() : null;
};

const foldPath = (s: string) => s.normalize("NFC").toLocaleLowerCase();

/**
 * How folder paths match the text typed to find one: "text" when the path holds it as
 * typed, "words" when the path holds every word of it, in any order and at any level
 * ("receipts 2026" finds "Receipts/2026"), null when neither. Upper and lower case are
 * the same; a word may be a part of a name. Empty text matches every path.
 */
export function folderMatcher(typed: string): (path: string) => "text" | "words" | null {
  const text = foldPath(typed.trim());
  const words = text.split(/\s+/);
  return (path) => {
    const p = foldPath(path);
    if (p.includes(text)) return "text";
    return words.every((w) => p.includes(w)) ? "words" : null;
  };
}
