# Laser scanning lens, 1 element

- lens: US5875051A/first-embodiment-example-6
- source: US5875051A
- example: First embodiment, Example 6, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of one lens. Toric surfaces give it a different
power across the scan line: there it images the mirror facet onto the drum, so that a tilted facet
does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it (special toric surface): r(Y) = r + D2 Y² + D4 Y⁴
  + D6 Y⁶ + D8 Y⁸ + D10 Y¹⁰ + D12 Y¹², with Y along the scan line. The patent calls the coefficients
  b to g. The radius cell has r, the value on the axis (a in the patent).

## System

- Object at a distance of 398.196 from surface 1.
- Stop: 22.274 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 107.1, x: -22 | 10 | 1.53664 | asphere |
| 2 | toroid | y: -119.99, x: -9.807 | 142.927 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -60.197 | -3.5107E-06 | 2.0684E-09 | -8.9722E-14 | 1.1672E-17 |
| 2 | 4.78039 | -3.4156E-06 | 1.5437E-09 | -1.8765E-12 | 1.4637E-15 |

Radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 | D12 |
|---|---|---|---|---|---|---|
| 1 | -0.25751 | 0.00449657 | -4.466449e-05 | 1.956944e-07 | -3.87e-10 | 2.792783e-13 |
| 2 | -0.01662605 | 0.0001870374 | -1.27425e-06 | 4.079722e-09 | -6.029437e-12 | 3.315003e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 45 deg | 108 | mm | 1.08 | printed | half of the scanning width W, in text.md |
| magnification_t | magnification across the scan line from the turning mirror to the drum, absolute value |  | 4.42 |  | 0.053 | printed | |β(0)| of the example, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror runs slightly apart: it comes from a point 375.922 mm in front of
  the mirror (S = -375.922 in the patent).
- Surface 2: the patent prints R = -119.11 and C = -1.8756E-12 here, and -119.99 and -1.8765E-12 in
  Example 11, the same lens. Those are taken; they give the sharper focus.
- Check: from 0 to 45 degrees the focus stays within 0.5 mm of the drum along the scan line and
  within 1.1 mm across it, with the changing radius.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -4.44: the
  image lies 143.6 mm behind the lens, the drum 142.9 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
