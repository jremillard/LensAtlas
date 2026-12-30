# Zoom lens, 17 elements, 18.5 to 137.1 mm, f/3.6 to 5.92

- lens: US11635603B2/example-1
- source: US11635603B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 137.1
- f_number: 3.6 to 5.92
- half_field_deg: 39.05 to 5.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus
and manufacturing method for variable power optical system". It has 17 elements and 3 aspheric
surfaces. The focal length is 18.5 to 137.1 mm at f/3.6 to 5.92, with a half field of 39.05 to 5.81
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 39.05 | 1.5 | 2.8 | 24.136 | 9.609 | 38.014014 |
| 2 | 69.8 | 5.48 | 11.335 | 26.47 | 4.647 | 7.594 | 5.561 | 75.064253 |
| 3 | 137.1 | 5.92 | 5.81 | 40.393 | 7.254 | 3 | 5 | 82.969659 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.4444 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 65.7391 | 8.1 | 1.59319 / 67.9 | element 2 |
| 3 | -279.8993 | 0.1 | air |  |
| 4 | 52.3714 | 5.642 | 1.816 / 46.62 | element 3 |
| 5 | 145.444 | d5 | air |  |
| 6 | 200 | 0.15 | 1.55389 / 38.23 | element 4, asphere |
| 7 | 209.8495 | 1.2 | 1.772499 / 49.61 | element 5 |
| 8 | 13.145 | 7.067 | air |  |
| 9 | -44.1409 | 1 | 1.882997 / 40.76 | element 6 |
| 10 | 73.499 | 0.972 | air |  |
| 11 | 33.3323 | 5.131 | 1.84666 / 23.78 | element 7 |
| 12 | -33.7584 | d12 | air |  |
| 13 | -30.5788 | 1 | 1.816 / 46.62 | element 8, asphere |
| 14 | 91.7167 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 23.1362 | 1 | 1.90265 / 35.7 | element 9 |
| 17 | 16.083 | 4.4 | 1.528284 / 56.95 | element 10 |
| 18 | -34.2215 | 0.1 | air |  |
| 19 | 21.5394 | 4.256 | 1.49782 / 82.51 | element 11 |
| 20 | -30.0815 | 1 | 1.90366 / 31.27 | element 12 |
| 21 | -404.9013 | 2.791 | air |  |
| 22 | -56.4055 | 1 | 1.729157 / 54.66 | element 13, asphere |
| 23 | 14.6457 | 2.576 | 1.85026 / 32.35 | element 14 |
| 24 | 30.4317 | d24 | air |  |
| 25 | 306.4339 | 3.55 | 1.48749 / 70.4 | element 15 |
| 26 | -29.9125 | 0.1 | air |  |
| 27 | 62.6797 | 7.421 | 1.48749 / 70.4 | element 16 |
| 28 | -15.5 | 1.301 | 1.882997 / 40.76 | element 17 |
| 29 | -34.7471 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 21.2541 | 2.37311E-06 | -3.87675E-09 | -4.25245E-11 | 9.37969E-14 |
| 13 | -1.1061 | 9.88612E-07 | -4.78288E-08 | 1.14604E-09 | -6.39255E-12 |
| 22 | -0.4236 | 4.90141E-06 | 6.98139E-08 | -4.01292E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 69.8 | mm | 0.279 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 137.1 | mm | 0.548 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.02 | mm | 0.15208 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 75.07 | mm | 0.30028 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.97 | mm | 0.33188 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.05 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
