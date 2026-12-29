# Wide-angle projection lens with even light, 48.2 mm, F/3

- lens: US5200861A/table-3
- source: US5200861A
- example: Table 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 48.2
- f_number: 3.0
- half_field_deg: 41.3
- magnification: -0.04673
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

- Object at a distance of 1013.898 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.8015 | 5.5 | 1.49378 / 56.95 | asphere |
| 2 | 18.8153 | 11.98 | air | asphere |
| 3 | infinity | 11.1499 | air | stop |
| 4 | -18.8153 | 5.5 | 1.49378 / 56.95 | asphere |
| 5 | -32.8015 | 0.2 | air | asphere |
| 6 | -185.2716 | 13 | 1.51872 / 64.02 |  |
| 7 | -32.2108 | 14.885 | air |  |
| 8 | 237.7289 | 27 | 1.51872 / 64.02 |  |
| 9 | -40.1654 | 3.5 | 1.81264 / 25.27 |  |
| 10 | -150.1598 | 0.2 | air |  |
| 11 | 77.1191 | 21 | 1.51872 / 64.02 |  |
| 12 | infinity | 0.2 | air |  |
| 13 | 74.9029 | 12 | 1.49378 / 56.95 | asphere |
| 14 | -500 | 52.5522 | air |  |
| 15 | infinity | 7.5 | 1.52458 / 59.20 |  |
| 16 | infinity | 0.0071 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.1254E-05 | 5.6903E-08 | -6.2128E-10 | 4.5344E-12 | -1.4394E-14 | 2.026E-17 |
| 2 | 0 | 2.0543E-05 | 1.8301E-07 | -1.1631E-09 | 5.8893E-12 | 3.9371E-15 | 2.7849E-17 |
| 4 | 0 | -2.0543E-05 | -1.8301E-07 | 1.1631E-09 | -5.8893E-12 | -3.9371E-15 | -2.7849E-17 |
| 5 | 0 | -2.1254E-05 | -5.6903E-08 | 6.2128E-10 | -4.5344E-12 | 1.4394E-14 | -2.026E-17 |
| 13 | 0 | -2.5664E-06 | 2.2422E-10 | -1.2244E-13 | 1.0463E-17 | 1.8431E-20 | -4.265E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.2 | mm | 0.0964 | printed | Table 16 |
| magnification | magnification |  | -0.04673 |  | 0.000187 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 17.48 mm.
- The patent prints the number of surface 10 as S11. It is the tenth line of the table.
- The last plate is part of the display or tube.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
