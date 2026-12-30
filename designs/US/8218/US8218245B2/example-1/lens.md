# Zoom lens, 16 elements, 14.28 to 147.00 mm, f/3.63 to 5.70

- lens: US8218245B2/example-1
- source: US8218245B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.28 to 147.00
- f_number: 3.63 to 5.70
- half_field_deg: 39.45 to 4.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 16 elements and 4 aspheric
surfaces. The focal length is 14.28 to 147.00 mm at f/3.63 to 5.70, with a half field of 39.45 to
4.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.63 | 39.45 | 1.00 | 2.70 | 21.43 | 7.76 | 0.41 |
| 2 | 25.23 | 3.75 | 23.33 | 14.23 | 2.70 | 12.94 | 5.22 | 11.31 |
| 3 | 45.73 | 4.40 | 13.37 | 29.39 | 2.70 | 7.85 | 3.32 | 23.85 |
| 4 | 82.81 | 5.78 | 7.56 | 39.65 | 2.70 | 3.85 | 1.62 | 43.03 |
| 5 | 147.00 | 5.70 | 4.29 | 55.71 | 2.70 | 1.13 | 1.20 | 43.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.618 | 2.65 | 1.85026 / 32.27 | element 1 |
| 2 | 56.548 | 0.45 | air |  |
| 3 | 58.731 | 6.5 | 1.497 / 81.54 | element 2 |
| 4 | 1683.67 | 0.2 | air |  |
| 5 | 52.533 | 5.2 | 1.497 / 81.54 | element 3 |
| 6 | 273.171 | d6 | air |  |
| 7 | 90.806 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 8 | 63.573 | 1.4 | 1.883 / 40.76 | element 5 |
| 9 | 13.049 | 6.48 | air |  |
| 10 | -27.461 | 1.05 | 1.60311 / 60.64 | element 6 |
| 11 | 40.669 | 0.2 | air |  |
| 12 | 40.595 | 4.2 | 1.68893 / 31.07 | element 7 |
| 13 | -28.664 | d13 | air |  |
| 14 | -19.208 | 1 | 1.6968 / 55.53 | element 8 |
| 15 | 19.938 | 3.1 | 1.801 / 34.97 | element 9 |
| 16 | -132.991 | d16 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 28.9 | 3 | 1.497 / 81.54 | element 10 |
| 19 | -83.043 | 0.2 | air |  |
| 20 | 22.359 | 5.45 | 1.58267 / 46.42 | element 11 |
| 21 | -22.265 | 1 | 1.8061 / 40.92 | element 12 |
| 22 | 27.235 | d22 | air |  |
| 23 | 20.229 | 4.79 | 1.497 / 81.54 | element 13, asphere |
| 24 | -31.055 | 0.2 | air | asphere |
| 25 | -52.455 | 1.93 | 1.497 / 81.54 | element 14 |
| 26 | -33.376 | 0.2 | air |  |
| 27 | 119.322 | 1 | 1.7859 / 44.2 | element 15 |
| 28 | 12.871 | 4.6 | 1.51633 / 64.14 | element 16 |
| 29 | 339.93 | d29 | air | asphere |
| 30 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 31 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -130 | 4.529E-05 | -2.36519E-07 | 9.84174E-10 | -1.91016E-12 |
| 23 | -0.858 | -2.868E-05 | -2.37382E-07 | -7.90089E-11 | 3.4739E-12 |
| 24 | 0 | -8.53186E-06 | -3.03923E-07 | 1.88936E-09 | -5.94955E-12 |
| 29 | 0 | 1.96597E-05 | 1.79997E-07 | -3.9362E-09 | 7.29692E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | Numeric Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 31.02 | mm | 0.0312 | printed | Numeric Example 1 in text.md |
| f_2 | focal length | position 2 | 25.23 | mm | 0.101 | printed | Numeric Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.02 | mm | 0.02 | printed | Numeric Example 1 in text.md |
| f_3 | focal length | position 3 | 45.73 | mm | 0.183 | printed | Numeric Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.02 | mm | 0.0874 | printed | Numeric Example 1 in text.md |
| f_4 | focal length | position 4 | 82.81 | mm | 0.331 | printed | Numeric Example 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 31.02 | mm | 0.0903 | printed | Numeric Example 1 in text.md |
| f_5 | focal length | position 5 | 147.00 | mm | 0.588 | printed | Numeric Example 1 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 31.02 | mm | 0.0823 | printed | Numeric Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed space behind surface 16 is wrong at positions 2 to 5: 9.56, 5.45, 4.00, 1.75. The
  values here come from the printed total length and back focus. With them all five focal lengths
  and the image distance agree with the print; with the printed ones the focal length is up to 30 %
  off.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
