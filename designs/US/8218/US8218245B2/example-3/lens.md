# Zoom lens, 16 elements, 14.28 to 147.00 mm, f/3.64 to 5.77

- lens: US8218245B2/example-3
- source: US8218245B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.28 to 147.00
- f_number: 3.64 to 5.77
- half_field_deg: 39.37 to 4.285
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 16 elements and 4 aspheric
surfaces. The focal length is 14.28 to 147.00 mm at f/3.64 to 5.77, with a half field of 39.37 to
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
| 1 | 14.28 | 3.64 | 39.37 | 1.98 | 19.82 | 11.42 | 0.68 |
| 2 | 25.23 | 3.94 | 23.41 | 15.69 | 11.88 | 6.73 | 11.36 |
| 3 | 45.89 | 4.36 | 13.35 | 31.57 | 7.17 | 3.74 | 23.77 |
| 4 | 82.81 | 5.54 | 7.565 | 42.70 | 3.46 | 1.53 | 41.71 |
| 5 | 147.00 | 5.77 | 4.285 | 58.71 | 0.67 | 1.00 | 44.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.239 | 2.65 | 1.85026 / 32.27 | element 1 |
| 2 | 60.469 | 0.44 | air |  |
| 3 | 62.839 | 6.3 | 1.497 / 81.54 | element 2 |
| 4 | -5475.194 | 0.2 | air |  |
| 5 | 53.62 | 5.4 | 1.497 / 81.54 | element 3 |
| 6 | 291.069 | d6 | air |  |
| 7 | 2010.515 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 8 | 100.887 | 1.4 | 1.883 / 40.76 | element 5 |
| 9 | 13.434 | 5.9 | air |  |
| 10 | -28.783 | 1.05 | 1.6968 / 55.53 | element 6 |
| 11 | 13.498 | 0.01 | 1.56384 / 60.7 | element 7 |
| 12 | 13.498 | 6 | 1.79504 / 28.57 | element 8 |
| 13 | -39.705 | 1.87 | air |  |
| 14 | -15.375 | 1 | 1.6779 / 50.72 | element 9 |
| 15 | -27.19 | d15 | air |  |
| 16 | infinity | 1.94 | air | stop |
| 17 | 28.982 | 3.1 | 1.497 / 81.54 | element 10 |
| 18 | -66.731 | 0.2 | air |  |
| 19 | 35.615 | 4.67 | 1.58313 / 59.38 | element 11 |
| 20 | -18.545 | 1 | 1.804 / 46.57 | element 12 |
| 21 | 43.986 | d21 | air |  |
| 22 | 19.53 | 4.1 | 1.497 / 81.54 | element 13, asphere |
| 23 | -48.815 | 2.1 | air | asphere |
| 24 | -50.523 | 1.69 | 1.51633 / 64.14 | element 14 |
| 25 | -30.895 | 0.22 | air |  |
| 26 | 88.144 | 1 | 1.788 / 47.37 | element 15 |
| 27 | 12.117 | 5.5 | 1.51633 / 64.14 | element 16 |
| 28 | -260.135 | d28 | air | asphere |
| 29 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 30 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -99.589 | 3.84229E-05 | -1.00234E-07 | 3.42734E-10 | -3.08633E-13 |
| 22 | -0.41 | -2.51348E-05 | -1.8793E-07 | 1.09632E-09 | -2.41077E-12 |
| 23 | 0.921 | -1.0955E-05 | -1.7721E-07 | 1.69378E-09 | -4.47773E-12 |
| 28 | 13.187 | 2.29188E-05 | 7.74416E-09 | -7.09982E-10 | -7.88007E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | Numeric Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 31.02 | mm | 0.0317 | printed | Numeric Example 3 in text.md |
| f_2 | focal length | position 2 | 25.23 | mm | 0.101 | printed | Numeric Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.02 | mm | 0.02 | printed | Numeric Example 3 in text.md |
| f_3 | focal length | position 3 | 45.89 | mm | 0.184 | printed | Numeric Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.02 | mm | 0.02 | printed | Numeric Example 3 in text.md |
| f_4 | focal length | position 4 | 82.81 | mm | 0.331 | printed | Numeric Example 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 31.02 | mm | 0.02 | printed | Numeric Example 3 in text.md |
| f_5 | focal length | position 5 | 147.00 | mm | 0.588 | printed | Numeric Example 3 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 31.02 | mm | 0.0436 | printed | Numeric Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed space behind surface 15 is wrong at positions 2 to 5: 10.05, 4.00, 2.34, 1.75. The
  values here come from the printed total length and back focus. With them all five focal lengths
  and the image distance agree with the print; with the printed ones the focal length is up to 30 %
  off.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
