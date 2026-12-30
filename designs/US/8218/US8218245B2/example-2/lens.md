# Zoom lens, 16 elements, 14.28 to 147.00 mm, f/3.64 to 5.77

- lens: US8218245B2/example-2
- source: US8218245B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.28 to 147.00
- f_number: 3.64 to 5.77
- half_field_deg: 39.45 to 4.285
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 16 elements and 4 aspheric
surfaces. The focal length is 14.28 to 147.00 mm at f/3.64 to 5.77, with a half field of 39.45 to
4.285 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.64 | 39.45 | 1.50 | 20.87 | 11.38 | 0.34 |
| 2 | 25.23 | 3.88 | 23.45 | 15.00 | 12.62 | 6.79 | 10.99 |
| 3 | 45.93 | 4.32 | 13.36 | 30.37 | 7.65 | 3.86 | 23.61 |
| 4 | 82.81 | 5.65 | 7.57 | 40.68 | 3.83 | 1.57 | 42.57 |
| 5 | 147.00 | 5.77 | 4.285 | 56.89 | 1.11 | 1.00 | 44.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.328 | 2.65 | 1.85026 / 32.27 | element 1 |
| 2 | 45.436 | 0.25 | air |  |
| 3 | 45.25 | 7 | 1.497 / 81.54 | element 2 |
| 4 | 299.8 | 0.2 | air |  |
| 5 | 63.176 | 4.7 | 1.497 / 81.54 | element 3 |
| 6 | 335.857 | d6 | air |  |
| 7 | 481.667 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 8 | 86.862 | 1.4 | 1.883 / 40.76 | element 5 |
| 9 | 13.436 | 5.9 | air |  |
| 10 | -28.537 | 1.05 | 1.6968 / 55.53 | element 6 |
| 11 | 13.637 | 0.01 | 1.56384 / 60.7 | element 7 |
| 12 | 13.637 | 6 | 1.79504 / 28.57 | element 8 |
| 13 | -40.799 | 1.89 | air |  |
| 14 | -15.262 | 1 | 1.65844 / 50.88 | element 9 |
| 15 | -27.963 | d15 | air |  |
| 16 | infinity | 1.51 | air | stop |
| 17 | 30.272 | 3 | 1.497 / 81.54 | element 10 |
| 18 | -62.692 | 0.2 | air |  |
| 19 | 34.297 | 4.64 | 1.58313 / 59.38 | element 11 |
| 20 | -19.038 | 1 | 1.804 / 46.57 | element 12 |
| 21 | 44.212 | d21 | air |  |
| 22 | 20.025 | 3.89 | 1.497 / 81.54 | element 13, asphere |
| 23 | -60.938 | 1.5 | air | asphere |
| 24 | -65.716 | 2.84 | 1.51633 / 64.14 | element 14 |
| 25 | -31.116 | 0.27 | air |  |
| 26 | 90.045 | 1 | 1.788 / 47.37 | element 15 |
| 27 | 12.216 | 5.5 | 1.51633 / 64.14 | element 16 |
| 28 | -234.323 | d28 | air | asphere |
| 29 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 30 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -8.762 | 3.71514E-05 | -1.08617E-07 | 4.69314E-10 | -5.72623E-13 |
| 22 | -0.419 | -2.44119E-05 | -1.87312E-07 | 1.09982E-09 | -3.0075E-12 |
| 23 | 0.86 | -1.09348E-05 | -1.78033E-07 | 1.65893E-09 | -4.96813E-12 |
| 28 | 214.764 | 2.20719E-05 | 4.36036E-09 | -5.94779E-10 | -7.55665E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | Numeric Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 31.02 | mm | 0.02 | printed | Numeric Example 2 in text.md |
| f_2 | focal length | position 2 | 25.23 | mm | 0.101 | printed | Numeric Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.02 | mm | 0.02 | printed | Numeric Example 2 in text.md |
| f_3 | focal length | position 3 | 45.93 | mm | 0.184 | printed | Numeric Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.02 | mm | 0.0232 | printed | Numeric Example 2 in text.md |
| f_4 | focal length | position 4 | 82.81 | mm | 0.331 | printed | Numeric Example 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 31.02 | mm | 0.163 | printed | Numeric Example 2 in text.md |
| f_5 | focal length | position 5 | 147.00 | mm | 0.588 | printed | Numeric Example 2 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 31.02 | mm | 0.0503 | printed | Numeric Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed space behind surface 15 is wrong at positions 2 to 5: 10.27, 4.22, 2.87, 1.75. The
  values here come from the printed total length and back focus. With them all five focal lengths
  and the image distance agree with the print; with the printed ones the focal length is up to 30 %
  off.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
