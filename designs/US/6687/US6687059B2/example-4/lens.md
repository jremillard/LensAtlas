# Zoom lens, 13 elements, 7.002 to 21 mm, f/2.01 to 2.82

- lens: US6687059B2/example-4
- source: US6687059B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.002 to 21
- f_number: 2.01 to 2.82
- half_field_deg: 38.15 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 13 elements and 3 aspheric
surfaces. The focal length is 7.002 to 21 mm at f/2.01 to 2.82, with a half field of 38.15 to 14.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 7.0018 | 2.0075 | 38.15 | 39.70727 | 2.1 | 11.97541 | 2.4 |
| 2 | 13.6989 | 2.3274 | 21.9 | 10.23382 | 7.38565 | 6.6898 | 7.68554 |
| 3 | 20.9999 | 2.818 | 14.7 | 1.5 | 13.07541 | 1 | 13.37542 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.3769 | 1.5 | 1.7859 / 44.2 | element 1 |
| 2 | 14.1723 | 6.5 | air |  |
| 3 | 78.1671 | 1.5 | 1.6968 / 55.53 | element 2 |
| 4 | 21.558 | 3 | air | asphere |
| 5 | -126.7015 | 4.5 | 1.72825 / 28.46 | element 3 |
| 6 | -32.4354 | 1.5 | 1.60311 / 60.64 | element 4 |
| 7 | 96.6504 | d7 | air |  |
| 8 | -26.7539 | 0.9 | 1.80518 / 25.42 | element 5 |
| 9 | -181.1768 | 4.5 | 1.56384 / 60.67 | element 6 |
| 10 | -19.0577 | 0.2 | air |  |
| 11 | 18.7226 | 4.5 | 1.6935 / 53.34 | element 7, asphere |
| 12 | -73.0693 | d12 | air |  |
| 13 | infinity | 2.7647 | air | stop |
| 14 | -50.6452 | 3 | 1.84666 / 23.78 | element 8 |
| 15 | -19.2095 | 1 | 1.56384 / 60.67 | element 9 |
| 16 | 17.1621 | 3 | air |  |
| 17 | -32.6944 | 1 | 1.6968 / 55.53 | element 10 |
| 18 | -72.4992 | d18 | air |  |
| 19 | 2586.4779 | 1.2 | 1.84666 / 23.78 | element 11 |
| 20 | 13.1575 | 6 | 1.56384 / 60.67 | element 12 |
| 21 | -32.2541 | 0.2 | air |  |
| 22 | 26.5743 | 5 | 1.6935 / 53.34 | element 13, asphere |
| 23 | -34.4285 | d23 | air |  |
| 24 | infinity | 17 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 27 | infinity | 1 | air |  |
| 28 | infinity | 0.75 | 1.52249 / 59.84 |  |
| 29 | infinity | 1.3394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -3.9486E-05 | -3.9019E-08 | 0 |
| 11 | 0 | -2.2138E-05 | -6.3498E-08 | 7.7855E-11 |
| 22 | 0 | -3.1795E-06 | 6.2923E-08 | -1.0846E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.0018 | mm | 0.028 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.6989 | mm | 0.0548 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 20.9999 | mm | 0.084 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
