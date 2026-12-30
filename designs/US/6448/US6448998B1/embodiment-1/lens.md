# Laser scanning lens, 2 elements, half field 38 degrees

- lens: US6448998B1/embodiment-1
- source: US6448998B1
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 38
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a high-resolution laser printer, by Ricoh, made of two lenses that stand far
apart. It writes a spot of about 0.03 mm. The curvature of the surfaces across the scan line changes
along it, differently on the two sides, and the last surface is aspheric in both directions. Toric
surfaces give it a different power across the scan line: there it images the mirror facet onto the
drum, so that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: Cs(Y) = 1/Rs0 + D1 Y + D2 Y² + … + D12 Y¹²
  (B1 to B12 in the patent), with Y along the scan line. The radius cell has Rs0, the value on the
  axis. The radius is measured in the plane parallel to the axis.
- Surface 4 across the scan line: x = Cs Z² / (1 + sqrt(1 - (1+Ks) Cs² Z²)) + sum of the terms x^m
  y^n, with Ks = C0 + C1 Y + C2 Y² + … (C0 is Ks0 in the patent) and Z (the x of the terms) across
  the scan line. The terms x^4 y^n are I_n of the patent, the terms x^6 y^n are K_n. The patent does
  not write out the power of Z for the K terms; 6 follows from the order of the letters.

## System

- Object at infinity.
- Stop: 72.56 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 38 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 1616.426, x: -50.145 | 35 | 1.52398 | asphere |
| 2 | toroid | y: -146.513, x: -199.813 | 61.933 | air | asphere |
| 3 | toroid | y: 400.875, x: -72.026 | 14 | 1.52398 | asphere |
| 4 | toroid | y: 824.882, x: -27.588 | 160.556 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 197.58 | 1.2807E-08 | -6.3739E-13 | -9.4279E-17 | 5.9653E-21 | 0 | 0 |
| 2 | -0.1857 | 1.7743E-08 | 1.3838E-13 | -4.3545E-17 | 7.1684E-21 | 0 | 0 |
| 3 | -12.603 | -7.3492E-09 | -2.1056E-13 | 8.1727E-18 | 5.4093E-22 | -1.0819E-26 | -2.0391E-32 |
| 4 | -71.068 | -1.3238E-08 | 9.6624E-14 | 1.8875E-17 | -3.1016E-22 | 7.2979E-27 | 2.3052E-32 |

Change of the curvature across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.1619e-05 | 2.276e-06 | 2.7143e-09 | -1.5441e-10 | -4.2654e-13 | 6.4174e-15 | 9.1795e-19 | -1.23e-19 | 1.4532e-20 | -1.8814e-22 | -1.4681e-24 | -2.6702e-26 |
| 2 | 0 | -2.1247e-06 | 0 | 1.8045e-11 | 0 | 2.7156e-14 | 0 | 6.9237e-19 | 0 | -2.6853e-22 | 0 | -5.7783e-26 |
| 3 | 0 | -1.9618e-07 | 0 | 2.2296e-11 | 0 | -1.0216e-15 | 0 | 1.0811e-20 | 0 | 6.3632e-25 | 0 | -3.6449e-29 |
| 4 | -8.546e-07 | 4.1615e-07 | -2.5226e-11 | -2.9599e-11 | 2.1135e-16 | 1.1604e-15 | 4.3715e-22 | -1.0981e-21 | 5.5597e-24 | -7.7846e-25 | -1.6169e-29 | 3.2622e-30 |

Conic constant of surface 4 across the scan line (no diffraction here):

| surface | C0 | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.39399 | 0.0001796 | 2.4246e-06 | 4.4377e-08 | 4.5838e-10 | -2.438e-12 | -3.3957e-14 | 4.1317e-17 | 6.8052e-19 |

Higher terms of surface 4 across the scan line:

| term | surface 4 |
|---|---|
| x^4 y^0 | 2.8688e-06 |
| x^4 y^1 | 4.0115e-11 |
| x^4 y^2 | 1.6903e-11 |
| x^4 y^3 | 3.5723e-14 |
| x^4 y^4 | -8.7422e-15 |
| x^4 y^5 | 1.9643e-18 |
| x^4 y^6 | 8.6034e-19 |
| x^4 y^7 | 6.1604e-23 |
| x^4 y^8 | -3.3469e-23 |
| x^4 y^9 | -3.6931e-28 |
| x^4 y^10 | 4.5355e-28 |
| x^6 y^0 | -1.5263e-09 |
| x^6 y^1 | -3.1009e-11 |
| x^6 y^2 | -8.9028e-12 |
| x^6 y^3 | 5.0172e-14 |
| x^6 y^4 | 3.2408e-15 |
| x^6 y^5 | -7.7026e-18 |
| x^6 y^6 | -4.1043e-19 |
| x^6 y^7 | 5.1175e-22 |
| x^6 y^8 | 2.3678e-23 |
| x^6 y^9 | 1.55e-26 |
| x^6 y^10 | -6.3709e-28 |
| x^6 y^11 | 1.748e-31 |
| x^6 y^12 | 6.5028e-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 160.556 | mm | 0.642 | printed | table of embodiment 1 (D5), in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent shifts the two lenses along the scan line by 0.406 and 0.403 mm from the ray to the
  middle of the line. The table here has them centered.
- Check over the whole scan of -38 to 38 degrees: the focus stays within 0.12 mm of the drum along
  the scan line and within 1.5 mm across it; the magnification from the mirror to the drum stays
  between 0.674 and 0.696. The patent prints 0.77 for this magnification.
- Embodiment 2 of the patent is left out: it prints the same coefficients for surfaces 2 and 3, so
  those of one of them are lost, and the beam does not focus.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.696:
  the image lies 160.5 mm behind the lens, the drum 160.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
