# Camera lens, 9 elements, f/2

- lens: US11187874B2/table-1
- source: US11187874B2
- example: Table 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.15
- f_number: 2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly". It
has 9 elements and 6 aspheric surfaces. The focal length is 1.15 mm at f/2, with a half field of 100
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.3 | 2.2 | 1.8 / 46.57 | element 1 |
| 2 | 6.88 | 3.07 | air |  |
| 3 | 8.75 | 0.95 | 1.8 / 46.57 | element 2 |
| 4 | 3.79 | 2 | air |  |
| 5 | 6.47 | 0.5 | 1.75 / 45.43 | element 3, asphere |
| 6 | 1.836 | 1.68 | air | asphere |
| 7 | -51.09 | 0.5 | 1.8 / 46.57 | element 4 |
| 8 | 10.1 | 4.4 | 1.85 / 23.79 | element 5 |
| 9 | -7.02 | 1.73 | air |  |
| 10 | infinity | -0.2 | air | stop |
| 11 | 3.72 | 1.21 | 1.61 / 57.54 | element 6, asphere |
| 12 | -5.31 | 0.41 | air | asphere |
| 13 | -16.36 | 0.5 | 1.85 / 23.79 | element 7 |
| 14 | 2.47 | 1.79 | 1.6 / 65.46 | element 8 |
| 15 | infinity | 1.57 | air |  |
| 16 | 5.67 | 1.4 | 1.61 / 57.54 | element 9, asphere |
| 17 | -8.72 | 0.5 | air | asphere |
| 18 | infinity | 0.7 | 1.52 / 64.21 |  |
| 19 | infinity | 0.591 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | -9.35 | -1.77E-03 | -1.38E-04 | -1.23E-06 | 2.82E-06 | -1.58E-07 | 0 | 0 |
| 6 | -0.75 | -6.94E-04 | 2.1E-04 | -4.81E-05 | -3.26E-06 | 4.96E-06 | 0 | 0 |
| 11 | 1.28 | -1.51E-03 | -2.5E-04 | 2.95E-04 | 1.58E-05 | -2.3E-06 | 0 | 0 |
| 12 | -2.44 | 7.47E-03 | -7.88E-04 | 7.67E-04 | -1.39E-05 | -7.49E-07 | 0 | 0 |
| 16 | -0.24 | 1.6E-03 | -5.83E-05 | -4.59E-05 | -2.54E-06 | 1.54E-06 | -8.29E-07 | 8.6E-08 |
| 17 | 4.86 | 9.97E-03 | -5.63E-04 | 1.1E-05 | 4.2E-06 | -7.21E-06 | 7.84E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.591 | mm | 0.023 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 1.15 | mm | 0.014 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 1.161 mm, 1.0 % above the printed 1.15 mm.
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.161 mm follows from the table.
