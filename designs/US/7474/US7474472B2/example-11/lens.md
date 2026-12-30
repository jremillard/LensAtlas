# Zoom lens, 7 elements, 8.1 to 23.55 mm, f/1.86 to 3.21

- lens: US7474472B2/example-11
- source: US7474472B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 23.55
- f_number: 1.86 to 3.21
- half_field_deg: 7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 7 elements and 8 aspheric surfaces. The focal length is 8.1 to 23.55 mm at f/1.86 to
3.21, with a half field of 7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 1.86 | 7 | 19.16 | 3.97 | 2.16 | 1.8 |
| 2 | 10.89 | 2.11 | not given | 11.95 | 4.97 | 4.03 | 0.81 |
| 3 | 23.55 | 3.21 | not given | 0.5 | 12.74 | 6.9 | 0.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.852 | 0.9 | 1.497 / 81.54 | element 1, asphere |
| 2 | 24.684 | 1.59 | 1.83918 / 23.85 | element 2 |
| 3 | 43.897 | d3 | air | asphere |
| 4 | 10.521 | 1.82 | 1.6935 / 53.21 | element 3, asphere |
| 5 | -77.251 | 0.8 | air | asphere |
| 6 | infinity | 0 | air | stop |
| 7 | 6.907 | 2.53 | 1.883 / 40.76 | element 4 |
| 8 | 87.359 | 0.59 | 1.83918 / 23.85 | element 5 |
| 9 | 4.354 | d9 | air | asphere |
| 10 | -30.574 | 1.99 | 1.8061 / 40.92 | element 6, asphere |
| 11 | -12.104 | d11 | air | asphere |
| 12 | 40 | 0.8 | 1.52542 / 55.78 | element 7, asphere |
| 13 | -73.398 | d13 | air |  |
| 14 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.172 | 4.06059E-04 | -6.07979E-06 | 5.43296E-08 | 3.25528E-11 | -2.48489E-12 | -2.01707E-15 |
| 3 | 0.172 | 1.68867E-04 | -1.1276E-06 | -1.24654E-07 | 4.77759E-09 | -6.82004E-11 | 3.36755E-13 |
| 4 | 0.172 | -1.43531E-04 | 2.42963E-07 | -8.81758E-08 | 2.81587E-09 | 0 | 0 |
| 5 | 0 | -2.60495E-05 | 7.62112E-07 | -2.59097E-09 | 1.04283E-09 | 0 | 0 |
| 9 | 0 | 2.21869E-04 | -5.83726E-06 | 2.76274E-07 | -1.82983E-08 | 0 | 0 |
| 10 | 0 | -5.33927E-04 | 1.39916E-05 | -1.37267E-07 | 4.11809E-09 | 0 | 0 |
| 11 | 0 | -5.20824E-04 | 1.11823E-05 | -1.36807E-07 | 3.68016E-09 | 0 | 0 |
| 12 | 0 | -1.2248E-03 | 4.02065E-05 | -1.24733E-06 | 1.99247E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 10.89 | mm | 0.0436 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 23.55 | mm | 0.0942 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
