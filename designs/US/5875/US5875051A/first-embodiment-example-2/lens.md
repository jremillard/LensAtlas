# Laser scanning lens, 1 element, 137.503 mm

- lens: US5875051A/first-embodiment-example-2
- source: US5875051A
- example: First embodiment, Example 2, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 137.503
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

- Object at infinity.
- Stop: 29.887 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 137.503 | 12.364 | 1.53664 | asphere |
| 2 | toroid | y: -154.248, x: -17.075 | 132.649 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -92.438 | -1.11822E-06 | 7.28745E-10 | -3.20311E-13 | 9.55204E-17 |
| 2 | 5.36873 | -2.513E-06 | 1.95625E-09 | -1.1849E-12 | 3.38272E-16 |

Radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | -0.004719 | 1.1918e-05 | -2.3684e-08 | 2.2979e-11 | -8.0723e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 137.503 | mm | 0.55 | printed | second embodiment of the patent, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 45 deg | 108 | mm | 1.08 | printed | half of the scanning width W, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror is parallel.
- Second embodiment, Example 1 is the same lens; it prints R1 = 237.503 and A1 without its minus
  sign.
- Check: from 0 to 45 degrees the focus stays within 0.7 mm of the drum along the scan line and
  within 1.6 mm across it, with the changing radius.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -3.58: the
  image lies 132.4 mm behind the lens, the drum 132.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
