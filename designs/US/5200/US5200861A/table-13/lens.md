# Wide-angle projection lens with even light, 48.6 mm, F/3

- lens: US5200861A/table-13
- source: US5200861A
- example: Table 13, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 48.6
- f_number: 3.0
- half_field_deg: 40.8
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

- Object at a distance of 1026.931 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.9168 | 5.5 | 1.49378 / 56.95 | asphere |
| 2 | 15.6657 | 20.43 | air | asphere |
| 3 | infinity | 11.1508 | air | stop |
| 4 | -18.4427 | 5.5 | 1.49378 / 56.95 | asphere |
| 5 | -22.17 | 0.2 | air | asphere |
| 6 | -4383.696 | 13 | 1.51872 / 64.02 |  |
| 7 | -30.4903 | 16.1968 | air |  |
| 8 | 366.0689 | 27 | 1.51872 / 64.02 |  |
| 9 | -39.5008 | 3.5 | 1.81264 / 25.27 |  |
| 10 | -417.097 | 0.2 | air |  |
| 11 | 60.7265 | 11 | 1.51872 / 64.02 |  |
| 12 | 103.6803 | 3.5 | air |  |
| 13 | 77.5843 | 10 | 1.49378 / 56.95 | asphere |
| 14 | -500 | 37.9922 | air |  |
| 15 | infinity | 7.5 | 1.52458 / 59.20 |  |
| 16 | infinity | 0.0062 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.1652E-06 | 1.6477E-07 | -1.1785E-09 | 4.6238E-12 | -8.9805E-15 | 7.24E-18 |
| 2 | 0 | -3.1867E-06 | 2.2815E-07 | -3.698E-09 | 3.0597E-11 | -1.2642E-13 | 2.1285E-16 |
| 4 | 0 | 1.0187E-05 | -5.59E-07 | 7.0504E-09 | -5.6198E-11 | 2.265E-13 | -3.6485E-16 |
| 5 | 0 | -1.459E-06 | -6.5322E-08 | 3.9611E-10 | -1.7857E-12 | 3.6369E-15 | -6.0169E-19 |
| 13 | 0 | -3.2759E-06 | 4.1121E-10 | -4.1352E-13 | 2.6198E-16 | -8.4179E-20 | 1.7419E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.6 | mm | 0.0972 | printed | Table 16 |
| magnification | magnification |  | -0.04673 |  | 0.000187 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 25.93 mm.
- The last plate is part of the display or tube.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
