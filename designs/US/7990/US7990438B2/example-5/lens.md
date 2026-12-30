# Zoom lens, 7 elements, 8.04 to 23.24 mm, f/1.84 to 3.51

- lens: US7990438B2/example-5
- source: US7990438B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.04 to 23.24
- f_number: 1.84 to 3.51
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Imaging apparatus adapted to implement
electrical image restoration processing". It has 7 elements and 7 aspheric surfaces. The focal
length is 8.04 to 23.24 mm at f/1.84 to 3.51, with a half field of 6 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.04 | 1.84 | 6 | 15.41 | 4.35 | 1.2 | 2.8 |
| 2 | 13.59 | 2.35 | not given | 5.04 | 7.69 | 4.08 | 1.05 |
| 3 | 23.24 | 3.51 | not given | 0.74 | 18.75 | 1.83 | 0.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.489 | 0.85 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 11.494 | 0.87 | air | asphere |
| 3 | 20.115 | 2 | 2.0033 / 28.27 | element 2 |
| 4 | 244.527 | d4 | air |  |
| 5 | infinity | 0.95 | air | stop |
| 6 | 8.02 | 2.47 | 1.58233 / 59.4 | element 3, asphere |
| 7 | -40.089 | 0.15 | air | asphere |
| 8 | 9.274 | 2.8 | 1.883 / 40.76 | element 4 |
| 9 | -3028.174 | 0.5 | 1.78472 / 25.68 | element 5 |
| 10 | 4.809 | d10 | air |  |
| 11 | 22.283 | 1.68 | 1.7433 / 49.33 | element 6 |
| 12 | -65.895 | d12 | air | asphere |
| 13 | -24.255 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -14.133 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.69022E-04 | 3.81608E-06 | -2.61953E-08 | -2.43105E-12 | 3.79084E-14 |
| 2 | -1.444 | -1.93476E-04 | 4.60911E-06 | -4.34788E-08 | 6.66389E-10 | -8.53759E-12 |
| 6 | -0.075 | -2.0826E-04 | 1.8785E-06 | -2.92497E-07 | 1.16787E-08 | 0 |
| 7 | 0 | 1.1803E-04 | -9.91336E-08 | -1.33341E-07 | 1.03182E-08 | 0 |
| 12 | 0 | -1.02018E-04 | 6.11413E-06 | -1.60498E-07 | 3.08977E-10 | 0 |
| 13 | 0 | 1.34327E-03 | -2.38101E-05 | 3.14569E-06 | -8.47907E-08 | 0 |
| 14 | 0 | 2.89973E-03 | -1.11093E-04 | 7.73839E-06 | -1.66208E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.04 | mm | 0.0322 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.59 | mm | 0.0544 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 23.24 | mm | 0.093 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
