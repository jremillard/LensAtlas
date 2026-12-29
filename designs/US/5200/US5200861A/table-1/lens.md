# Wide-angle projection lens with even light, 48.2 mm, F/3

- lens: US5200861A/table-1
- source: US5200861A
- example: Table 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.2
- f_number: 3.0
- half_field_deg: 40.0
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

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.7759 | 9.5508 | 1.49378 / 56.95 | asphere |
| 2 | 12.1386 | 8.6592 | air | asphere |
| 3 | infinity | 10.784 | air | stop |
| 4 | -17.5982 | 9.5508 | 1.49378 / 56.95 | asphere |
| 5 | -19.4379 | 10 | air | asphere |
| 6 | 161.5086 | 21 | 1.81100 / 40.10 |  |
| 7 | -71.6542 | 14.6401 | air |  |
| 8 | -570.3546 | 12 | 1.49378 / 56.95 | asphere |
| 9 | -66.3227 | 32.4526 | air |  |
| 10 | infinity | 7.5 | 1.52458 / 59.20 |  |
| 11 | infinity | -0.0023 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.5788E-06 | 6.0309E-09 | -4.9866E-10 | 4.3888E-12 | -1.6401E-14 | 2.0365E-17 |
| 2 | 0 | -2.2403E-05 | -6.0794E-08 | -1.0916E-09 | -6.8738E-12 | -3.652E-14 | -3.4102E-16 |
| 4 | 0 | -9.7469E-06 | -1.3167E-07 | 8.6263E-10 | 9.1896E-12 | 2.0544E-15 | 1.0921E-16 |
| 5 | 0 | -2.3516E-06 | -4.7123E-08 | 4.9286E-10 | -4.2291E-12 | 1.5942E-14 | -2.6909E-17 |
| 8 | 0 | -1.4926E-06 | -8.6105E-10 | 7.8499E-15 | 6.1834E-17 | 1.2293E-20 | -3.7025E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.2 | mm | 0.0964 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: Table 17 prints its distance from surface 1, 18.21 mm.
- Surface 3: the patent prints the last term as 10921E-15. The decimal point is missing. It is
  0.10921E-15 here.
- The last plate is part of the display or tube.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
