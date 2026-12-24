import { describe, expect, test } from "@jest/globals";
import { selectSubtitleLanguage } from "../modules/subtitle.js";

describe("automatic subtitle language selection", () => {
  test("prefers original audio over dubbed tracks", () => {
    expect(selectSubtitleLanguage({
      language: "en",
      formats: [{ language: "en", format_note: "dubbed" }, { language: "es", format_note: "original" }],
      automatic_captions: { "en-orig": [], "es-orig": [], en: [] }
    })).toBe("es-orig");
  });
  test("matches regional original tracks", () => {
    expect(selectSubtitleLanguage({ language: "es", automatic_captions: { "en-orig": [], "es-US-orig": [] } })).toBe("es-US-orig");
  });
  test("uses matching manual subtitles when original captions are absent", () => {
    expect(selectSubtitleLanguage({ language: "fr", subtitles: { en: [], fr: [] }, automatic_captions: { en: [] } })).toBe("fr");
  });
  test("prefers matching automatic captions over unrelated original tracks", () => {
    expect(selectSubtitleLanguage({ language: "es", automatic_captions: { "en-orig": [], es: [] } })).toBe("es");
  });
  test("falls back to an original track when audio language is unknown", () => {
    expect(selectSubtitleLanguage({ automatic_captions: { en: [], "ja-orig": [] } })).toBe("ja-orig");
  });
  test("falls back to available manual subtitles", () => {
    expect(selectSubtitleLanguage({ subtitles: { de: [] } })).toBe("de");
  });
  test("rejects missing captions", () => {
    expect(() => selectSubtitleLanguage({})).toThrow("No subtitle languages");
  });
});
