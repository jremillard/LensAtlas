# Laser scanning lens, 2 elements, 135.39 mm

- lens: US5541760A/embodiment-8
- source: US5541760A
- example: Eighth embodiment, Table 8, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.39
- half_field_deg: 45.6
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), made of two lenses. Toric surfaces
give it a different power across the scan line: there it images the mirror facet onto the drum, so
that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- The refractive index is that at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 31.5 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45.6 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 536.1, x: -50 | 5.46 | 1.48617 | asphere |
| 2 | toroid | y: -385.76, x: 180.6 | 2 | air | asphere |
| 3 | toroid | y: infinity, x: -70 | 14.5 | 1.51072 |  |
| 4 | toroid | y: -95, x: -13.56 | 131.54 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 5.2 | -4.54E-06 | 1.882E-09 | -2.91E-13 |
| 2 | 22 | -3.25E-06 | 7.22E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 135.39 | mm | 0.542 | printed | data of Eighth embodiment, Table 8, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 131.54 | mm | 0.526 | printed | data of Eighth embodiment, Table 8, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- A8 of surface 1 is printed -2.910e-12. With it the picture bends away by 70 mm at 30 degrees. With
  -2.91e-13 the beam stays sharp and lands within 0.5 mm of the right place along the whole scan, so
  the printed power of ten is a misprint.
- The half field of 45.6 degrees follows from a scan of 216 mm with the printed 135.5 mm per radian.
- The aspheric terms hold along the scan line. Across it the surfaces are circles with the second
  radius.
- A cylinder lens in front of the turning mirror (radius 17.88 mm across the scan line, 4.00 mm
  thick, 33.50 mm before the mirror) is left out.
- The glass lens is shifted by 1.36 mm across the scan line, which straightens the scan line. The
  table here is the lens without the shift.
- Embodiments 1 to 7 and 9 are not here: the powers of ten of their aspheric terms are damaged in
  the text.
- Check of the scan: at 15.2, 30.4 and 45.6 degrees the beam lands at 35.9, 71.9 and 107.8 mm; the
  focal length times the angle gives 35.9, 71.8 and 107.8 mm.
- Across the scan line the image of the turning mirror lies 140.3 mm behind the lens, with a
  magnification of -2.54. The drum is at 131.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
