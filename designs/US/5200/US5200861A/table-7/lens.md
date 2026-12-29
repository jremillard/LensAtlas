# Wide-angle projection lens with even light, 35.1 mm, F/2

- lens: US5200861A/table-7
- source: US5200861A
- example: Table 7, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 35.1
- f_number: 2.0
- half_field_deg: 34.2
- magnification: -0.03985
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

- Object at a distance of 866.7622 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.2577 | 5 | 1.49354 / 57.34 | asphere |
| 2 | 12.5376 | 8.1 | air | asphere |
| 3 | infinity | 8.1547 | air | stop |
| 4 | -12.5376 | 5 | 1.49354 / 57.34 | asphere |
| 5 | -18.2577 | 0.5 | air | asphere |
| 6 | -127.09 | 7 | 1.68081 / 55.29 |  |
| 7 | -31.8976 | 12.9715 | air |  |
| 8 | 83.6127 | 2 | 1.81264 / 25.27 |  |
| 9 | 29.8873 | 20 | 1.69660 / 53.04 |  |
| 10 | -97.2503 | 14.3655 | air |  |
| 11 | 28.8041 | 10 | 1.49354 / 57.34 | asphere |
| 12 | 52.9289 | 18.0283 | air | asphere |
| 13 | infinity | 5 | 1.52458 / 59.20 |  |
| 14 | infinity | 0.1794 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.4252E-05 | 2.3179E-07 | -5.7427E-09 | 9.4245E-11 | -6.338E-13 | 1.691E-15 |
| 2 | 0 | 1.7694E-05 | 7.1347E-08 | 4.8122E-09 | 4.703E-11 | -1.7779E-12 | 1.4207E-14 |
| 4 | 0 | -1.7694E-05 | -7.1347E-08 | -4.8122E-09 | -4.703E-11 | 1.7779E-12 | -1.4207E-14 |
| 5 | 0 | -2.4252E-05 | -2.3179E-07 | 5.7427E-09 | -9.4245E-11 | 6.338E-13 | -1.691E-15 |
| 11 | 0 | -5.7691E-06 | 2.8971E-09 | -2.9776E-11 | -3.7266E-16 | 1.1129E-17 | 3.6784E-21 |
| 12 | 0 | 9.3177E-06 | -2.4644E-08 | 1.4005E-11 | -1.9233E-14 | -2.064E-17 | 5.8652E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.1 | mm | 0.0702 | printed | Table 16 |
| magnification | magnification |  | -0.03985 |  | 0.000159 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 13.1 mm.
- The last plate is part of the display or tube.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
