# Laser scanning lens, 2 elements, half field 38 degrees

- lens: US6448998B1/embodiment-3
- source: US6448998B1
- example: Embodiment 3, in text.md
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
- Stop: 71.964 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 38 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -13040, x: -20.329 | 34.608 | 1.52398 | asphere |
| 2 | toroid | y: -123.555, x: -48.934 | 57.863 | air | asphere |
| 3 | toroid | y: 208.943, x: -72.025 | 8.549 | 1.52398 | asphere |
| 4 | toroid | y: 223.218, x: -27.865 | 163.909 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4529.3 | 1.9284E-09 | -4.9717E-13 | -1.2432E-16 | 8.1815E-21 | 0 | 0 |
| 2 | -0.16348 | 2.1097E-08 | 4.1361E-14 | -8.114E-17 | -7.8753E-21 | 0 | 0 |
| 3 | -16.137 | -6.3468E-09 | -5.0784E-13 | 1.6692E-17 | 2.9664E-22 | -5.0329E-27 | 1.4974E-32 |
| 4 | -20.129 | -2.5753E-08 | 2.2198E-13 | 9.8677E-18 | -1.8627E-22 | 5.4516E-27 | 1.1993E-31 |

Change of the curvature across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -7.3332e-07 | 1.0796e-05 | -2.7978e-09 | -9.4126e-10 | 5.9249e-13 | -1.1162e-13 | 1.5606e-16 | 1.3006e-17 | -6.4227e-20 | 8.5672e-23 | 5.5157e-24 | -6.2775e-26 |
| 2 | 3.093e-06 | -9.4868e-07 | -6.4516e-10 | -5.3114e-10 | 7.0445e-14 | 1.45e-13 | -1.3e-17 | 2.5717e-18 | 2.0335e-21 | -1.0234e-21 | 1.7665e-26 | -3.8069e-25 |
| 3 | 2.692e-06 | -2.9897e-07 | -1.4204e-10 | 2.4458e-11 | 6.4768e-15 | -5.5813e-16 | 5.0667e-20 | 1.1154e-20 | -3.3535e-23 | -2.0031e-24 | 2.028e-27 | 1.9016e-29 |
| 4 | 1.9073e-06 | 4.364e-07 | -3.0229e-10 | -3.036e-11 | 3.3461e-14 | 5.8128e-16 | -1.4522e-18 | -9.7428e-21 | -2.2784e-23 | 1.3085e-24 | 2.7738e-27 | 2.9926e-30 |

Conic constant of surface 4 across the scan line (no diffraction here):

| surface | C0 | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.46333 | 0.00020423 | 0.00023413 | -2.9304e-07 | -9.2471e-08 | 5.7472e-11 | 1.1886e-11 | -2.7926e-15 | -4.7391e-16 |

Higher terms of surface 4 across the scan line:

| term | surface 4 |
|---|---|
| x^4 y^0 | 2.8034e-06 |
| x^4 y^1 | -1.1104e-09 |
| x^4 y^2 | -2.4261e-10 |
| x^4 y^3 | -9.2195e-14 |
| x^4 y^4 | 7.9233e-14 |
| x^4 y^5 | 3.2684e-17 |
| x^4 y^6 | -8.5911e-18 |
| x^4 y^7 | -1.6547e-21 |
| x^4 y^8 | 2.9448e-22 |
| x^6 y^0 | -1.9982e-08 |
| x^6 y^1 | 5.4827e-11 |
| x^6 y^2 | 5.0154e-11 |
| x^6 y^3 | -4.0266e-14 |
| x^6 y^4 | -1.9884e-14 |
| x^6 y^5 | 7.8063e-18 |
| x^6 y^6 | 2.5034e-18 |
| x^6 y^7 | -3.8379e-22 |
| x^6 y^8 | -9.7915e-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 163.909 | mm | 0.656 | printed | table of embodiment 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent shifts the two lenses along the scan line by 0.851 and 0.848 mm from the ray to the
  middle of the line. The table here has them centered.
- Check over the whole scan of -38 to 38 degrees: the focus stays within 0.26 mm of the drum along
  the scan line and within 1.4 mm across it; the magnification from the mirror to the drum stays
  between 0.676 and 0.700. The patent prints 0.77 for this magnification.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.7: the
  image lies 163.8 mm behind the lens, the drum 163.9 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
