/** Phone helpers. Iranian local mobile numbers are normalised to +98. */

export function normalizePhone(value) {
  const raw = String(value || "").trim();
  let digits = raw.replace(/\D/g, "");

  if (!digits) return "";

  if (digits.startsWith("00")) digits = digits.slice(2);

  // Iranian mobile: 09xxxxxxxxx -> +989xxxxxxxxx
  if (digits.length === 11 && digits.startsWith("09")) {
    digits = `98${digits.slice(1)}`;
  } else if (digits.length === 10 && digits.startsWith("9")) {
    digits = `98${digits}`;
  }

  return `+${digits}`;
}

export function looksLikePhone(value) {
  const digits = String(value || "").replace(/\D/g, "");
  return digits.length >= 7 && /^[+\d\s()-]+$/.test(String(value || "").trim());
}

/** Format Iranian mobile numbers for display. */
export function formatPhone(value) {
  const phone = String(value || "");
  const match = phone.match(/^\+989(\d{2})(\d{3})(\d{4})$/);
  if (match) return `+98 9${match[1]} ${match[2]} ${match[3]}`;

  const generic = phone.match(/^\+(\d{1,3})(\d{3})(\d{3,4})(\d{0,4})$/);
  if (generic) return `+${generic[1]} ${generic[2]} ${generic[3]}${generic[4] ? ` ${generic[4]}` : ""}`;

  return phone;
}

/** Digits-only form for partial number matching in search. */
export function phoneDigits(value) {
  return String(value || "").replace(/\D/g, "");
}
