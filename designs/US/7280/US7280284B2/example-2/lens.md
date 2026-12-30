# Zoom lens, 17 elements, 7.1 to 13.7 mm, f/4

- lens: US7280284B2/example-2
- source: US7280284B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.1 to 13.7
- f_number: 4
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 17 elements and 4 aspheric
surfaces. The focal length is 7.1 to 13.7 mm at f/4, with a half field of 6 degrees. The table gives
3 positions.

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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d16 | d17 | d29 |
|---|---|---|---|---|---|---|
| 1 | 7.1 | 4 | 6 | 17 | 2.9 | 33.7 |
| 2 | 9.6 | 4 | not given | 9 | 1.1 | 40.8 |
| 3 | 13.7 | 4 | not given | 1 | 0.5 | 52.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.11 | 4 | 1.7859 / 44.2 | element 1 |
| 2 | 26.28 | 6.9 | air |  |
| 3 | 73.84 | 4 | 1.6935 / 53.18 | element 2, asphere |
| 4 | 23.46 | 13 | air | asphere |
| 5 | 58.97 | 2.7 | 1.883 / 40.76 | element 3 |
| 6 | 16.18 | 9.3 | air |  |
| 7 | -26.89 | 2 | 1.497 | element 4 |
| 8 | 27.47 | 0.2 | air |  |
| 9 | 22.93 | 9.2 | 1.50636 / 48.2 | element 5 |
| 10 | -27.19 | 0.2 | air |  |
| 11 | 124.07 | 6.1 | 1.61307 / 35.15 | element 6 |
| 12 | -16.1 | 1.3 | 1.9054 / 39.36 | element 7 |
| 13 | -46.5 | 5.1 | air |  |
| 14 | -31.85 | 1.2 | 1.71943 / 53.8 | element 8 |
| 15 | 23.01 | 2.4 | 1.86085 / 38.33 | element 9 |
| 16 | 660.84 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 13.54 | 4.4 | 1.51742 / 52.43 | element 10 |
| 19 | 41.17 | 1 | 1.883 / 40.76 | element 11 |
| 20 | 9.38 | 5.2 | 1.62004 / 36.26 | element 12 |
| 21 | -604.56 | 0.2 | air |  |
| 22 | 30.77 | 4 | 1.497 | element 13 |
| 23 | -16.1 | 1.1 | 1.717 / 47.92 | element 14 |
| 24 | 102.86 | 0.2 | air |  |
| 25 | 22.11 | 4.4 | 1.497 | element 15, asphere |
| 26 | -19.09 | 0.2 | air | asphere |
| 27 | -22.22 | 1.1 | 1.883 / 40.76 | element 16 |
| 28 | 21.37 | 5.8 | 1.48749 / 70.23 | element 17 |
| 29 | -13.75 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 4.36E-05 | -8.08E-08 | 9.94E-11 | -3.9E-14 | -6.99E-17 | 8.97E-20 | 2.52E-23 |
| 4 | 0 | 4.07E-05 | -3.81E-08 | -2.68E-10 | 8.78E-14 | 7.09E-16 | 9.78E-19 | -3.04E-21 |
| 25 | 0 | -1.58E-05 | 3.26E-07 | -7.53E-09 | 9.61E-12 | 0 | 0 | 0 |
| 26 | 0 | 6.91E-05 | 2.15E-07 | -9.21E-09 | 7.32E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 13.7 | mm | 0.0548 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
