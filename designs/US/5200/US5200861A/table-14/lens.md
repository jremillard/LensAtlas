# Wide-angle projection lens with even light, 93.6 mm, F/3

- lens: US5200861A/table-14
- source: US5200861A
- example: Table 14, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 93.6
- f_number: 3.0
- half_field_deg: 31.4
- magnification: -0.02941
- wavelength_um: 0.54607
- reading: AI

## Description

A wide-angle lens by U.S. Precision Lens, from the patent "Lens systems". It copies a picture, for
example of a small liquid crystal display, on a large screen, or the other way round. Two bent
lenses with their hollow sides towards each other stand on both sides of the stop, and stronger
lenses follow. On the short side all beams come in straight (telecentric), as such displays need it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3132.341 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.2005 | 10.6801 | 1.49378 / 56.95 | asphere |
| 2 | 35.5523 | 43.2199 | air | asphere |
| 3 | infinity | 19.6845 | air | stop |
| 4 | -38.7611 | 10.6801 | 1.49378 / 56.95 | asphere |
| 5 | -98.3762 | 0.3884 | air | asphere |
| 6 | -396.1563 | 25.244 | 1.74794 / 44.62 |  |
| 7 | -90.5061 | 25.5692 | air |  |
| 8 | 536.9179 | 10 | 1.49354 / 57.34 | asphere |
| 9 | -950.0001 | 0.2 | air |  |
| 10 | 326.7201 | 37 | 1.59142 / 61.03 |  |
| 11 | -105.1547 | 6.7495 | air |  |
| 12 | -122.8178 | 6.7965 | 1.81264 / 25.27 |  |
| 13 | 239.3103 | 6 | air |  |
| 14 | 191.4108 | 26 | 1.49354 / 57.34 | asphere |
| 15 | -121.3245 | 0.3884 | air |  |
| 16 | 126.8307 | 25 | 1.59142 / 61.03 |  |
| 17 | 281.5348 | 106.6943 | air |  |
| 18 | infinity | 7.5 | 1.52458 / 59.20 |  |
| 19 | infinity | -0.0003 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.8921E-07 | 6.0469E-09 | -1.1276E-11 | 1.2327E-14 | -6.7167E-18 | 1.4738E-21 |
| 2 | 0 | -2.5012E-06 | 1.3191E-08 | -3.8935E-11 | 6.4219E-14 | -5.2841E-17 | 1.6907E-20 |
| 4 | 0 | 1.0921E-06 | -7.8222E-09 | 4.8498E-11 | -1.3111E-13 | 1.624E-16 | -7.859E-20 |
| 5 | 0 | 1.3591E-07 | 3.1442E-10 | 7.8053E-14 | -1.5857E-15 | 1.6211E-18 | -5.2465E-22 |
| 8 | 0 | 2.4968E-07 | -5.4598E-11 | -1.2156E-15 | -1.5055E-18 | 7.631E-22 | -1.1056E-25 |
| 14 | 0 | -4.7229E-07 | 2.994E-11 | -9.8805E-16 | 8.1948E-22 | -8.3944E-23 | 2.2156E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 93.6 | mm | 0.1872 | printed | Table 16 |
| magnification | magnification |  | -0.02941 |  | 0.000118 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 53.9 mm.
- The patent prints the magnification as -.2941E.01. The minus sign of the exponent is missing, so
  -0.02941 is used. It fits the printed image distance.
- The last plate is part of the display or tube.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
