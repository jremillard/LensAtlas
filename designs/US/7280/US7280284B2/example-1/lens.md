# Zoom lens, 18 elements, 9.5 to 18.3 mm, f/4

- lens: US7280284B2/example-1
- source: US7280284B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.5 to 18.3
- f_number: 4
- half_field_deg: 56.45 to 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 18 elements and 3 aspheric
surfaces. The focal length is 9.5 to 18.3 mm at f/4, with a half field of 56.45 to 38.2 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d16 | d17 | d31 |
|---|---|---|---|---|---|---|
| 1 | 9.5 | 4 | 56.45 | 27.5 | 0.9 | 35.8 |
| 2 | 13.3 | 4 | 46.95 | 4.4 | 7.8 | 44.9 |
| 3 | 18.3 | 4 | 38.2 | 0.5 | 0.7 | 56.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.89 | 3.4 | 1.7859 / 44.2 | element 1 |
| 2 | 32.03 | 5.3 | air |  |
| 3 | 118.85 | 4 | 1.6935 / 53.18 | element 2, asphere |
| 4 | 25.43 | 10.6 | air | asphere |
| 5 | 81.92 | 2.6 | 1.497 | element 3 |
| 6 | 21.01 | 9.5 | air |  |
| 7 | -83.56 | 2.4 | 1.497 | element 4 |
| 8 | 29.65 | 7 | air |  |
| 9 | 44.78 | 9.4 | 1.58144 / 40.75 | element 5 |
| 10 | -22.78 | 1.6 | 1.8061 / 40.92 | element 6 |
| 11 | -45.86 | 5.8 | air |  |
| 12 | -45.98 | 2 | 1.60569 / 64.35 | element 7 |
| 13 | 112.25 | 0.7 | air |  |
| 14 | 82.46 | 3 | 1.63219 / 38.56 | element 8 |
| 15 | -41.85 | 1.4 | 1.8061 / 40.92 | element 9 |
| 16 | -130.83 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 19.89 | 1.7 | 1.84423 / 43.47 | element 10 |
| 19 | 14.81 | 4.7 | 1.50277 / 57.11 | element 11 |
| 20 | 2023.35 | 0.1 | air |  |
| 21 | 23.26 | 1.3 | 1.83481 / 42.71 | element 12 |
| 22 | 11.92 | 14.5 | 1.47601 / 48.03 | element 13 |
| 23 | -13.77 | 0.9 | 1.78904 / 51.29 | element 14 |
| 24 | -169.86 | 0.1 | air |  |
| 25 | 58.06 | 6 | 1.43875 | element 15 |
| 26 | -16.96 | 0.3 | air |  |
| 27 | -1187.28 | 2 | 1.883 / 40.76 | element 16 |
| 28 | 17.55 | 5 | 1.497 | element 17 |
| 29 | -122.49 | 0 | air |  |
| 30 | 155.04 | 2 | 1.48749 / 70.23 | element 18 |
| 31 | -73.19 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.54E-05 | -2.79E-08 | 1.9E-11 | -6.99E-15 |
| 4 | 0 | 1.83E-05 | 2.77E-08 | -1.62E-10 | 7.05E-14 |
| 31 | 0 | 1.01E-05 | -7.24E-29 | 7.02E-11 | -5.76E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.3 | mm | 0.0532 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 18.3 | mm | 0.0732 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
