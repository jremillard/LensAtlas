# Laser scanning lens, 2 elements

- lens: US6813051B2/example-2
- source: US6813051B2
- example: Example 2, Tables 4 and 5, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 31
- wavelength_um: 0.655
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 655 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: 1/r(Y) = 1/r + B1 Y + B2 Y² + B3 Y³ + …, with
  Y along the scan line and r the radius in the radius cell. It is measured in the plane parallel to
  the axis.

## System

- Object at infinity.
- Stop: 75.19 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 31 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -895.617, x: infinity | 21.51 | 1.527 | asphere |
| 2 | toroid | y: -123.584, x: infinity | 175.99 | air | asphere |
| 3 | toroid | y: -701.445, x: 27.064 | 3.71 | 1.527 | asphere |
| 4 | toroid | y: -719.598, x: 93.082 | 93.5 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 112.2 | -1.506E-07 | 4.353E-11 | -7.34E-15 | -8.802E-19 | 1.75E-22 | -8.111E-26 |
| 2 | 2.028 | 3.159E-08 | 3.164E-11 | -1.051E-15 | 7.556E-19 | 5.955E-23 | -7.268E-26 |
| 3 | -0.6432 | 8.123E-08 | -2.716E-12 | -7.289E-17 | 1.075E-21 | 1.245E-25 | 0 |
| 4 | -122.4 | 4.983E-08 | -8.062E-13 | -1.616E-16 | 1.655E-21 | 1.642E-25 | 0 |

Change of the curvature across the scan line:

| surface | B1 | B2 | B3 | B4 | B5 | B6 | B7 | B8 | B9 | B10 | B11 | B12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.748E-07 | 0 | -2.918E-12 | 0 | 1.775E-15 | 0 | -8.903E-20 | 0 | 1.05E-23 | 0 | -9.913E-28 |
| 4 | -2.56E-07 | 1.043E-07 | 3.147E-10 | 8.517E-12 | -1.301E-13 | -1.148E-15 | 2.067E-17 | 1.759E-19 | -1.435E-21 | -4.041E-24 | 3.621E-26 | -6.27E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| tilt | paraxial image of the turning mirror across the scan line (x), distance from the last surface: it lies on the drum |  | 93.5 | mm | 0.5 | printed | Table 4, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- K of surface 4 is printed -1.224E+12. The power of ten must be +02: then the focus along the scan
  line lies within 0.3 mm of the drum over the whole scan, with +12 the errors reach 7 mm.
- The patent prints a magnification of 0.36 across the scan line; the table gives 0.37.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.368:
  the image lies 93.8 mm behind the lens, the drum 93.5 mm.
- Check over the whole scan up to 31 degrees on both sides: along the scan line the focus stays
  within 0.3 mm of the drum. Across it the focus lies between +0.0 and +0.4 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 0.36 and 0.37.
- The table was read by an AI from the text of the patent and traced before it was taken.
