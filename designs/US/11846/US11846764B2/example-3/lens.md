# Zoom lens, 16 elements, 33.613 to 64.071 mm, f/2

- lens: US11846764B2/example-3
- source: US11846764B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.613 to 64.071
- f_number: 2
- half_field_deg: 22.9 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens, imaging optical device, and digital
apparatus". It has 16 elements and 2 aspheric surfaces. The focal length is 33.613 to 64.071 mm at
f/2, with a half field of 22.9 to 12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.613 | 2 | 22.902 | 1.926 | 16.47 | 30.782 | 3.544 | 16.886 |
| 2 | 45.949 | 2 | 17.173 | 21.352 | 9.584 | 16.672 | 5.306 | 16.694 |
| 3 | 64.071 | 2 | 12.496 | 36.146 | 4.224 | 2.199 | 6.393 | 20.648 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.807 | 9.145 | 1.58913 / 61.25 | element 1 |
| 2 | -1261.681 | d2 | air |  |
| 3 | 955.511 | 2.101 | 1.8061 / 40.73 | element 2 |
| 4 | 35.732 | 9.244 | air |  |
| 5 | -286.128 | 1.851 | 1.68893 / 31.16 | element 3 |
| 6 | 34.704 | 5.507 | 2.001 / 29.13 | element 4 |
| 7 | 99.749 | d7 | air |  |
| 8 | 317.133 | 1.72 | 1.48749 / 70.44 | element 5 |
| 9 | 47.002 | 5.021 | 1.84666 / 23.78 | element 6 |
| 10 | 455.88 | d10 | air |  |
| 11 | 244.645 | 4.611 | 1.58313 / 59.46 | element 7, asphere |
| 12 | -83.754 | 3.151 | air | asphere |
| 13 | infinity | 6.952 | air | stop |
| 14 | -44.906 | 1.969 | 1.64769 / 33.84 | element 8 |
| 15 | 124.483 | 8.78 | 1.497 / 81.61 | element 9 |
| 16 | -49.727 | 0.197 | air |  |
| 17 | 256.443 | 8.112 | 1.59282 / 68.62 | element 10 |
| 18 | -52.284 | 0.197 | air |  |
| 19 | 88.222 | 1.969 | 1.71736 / 29.5 | element 11 |
| 20 | 30.942 | 11.872 | 1.59282 / 68.62 | element 12 |
| 21 | -107.803 | d21 | air |  |
| 22 | 519.548 | 2.733 | 1.84666 / 23.78 | element 13 |
| 23 | -131.294 | 1.195 | 1.58144 / 40.89 | element 14 |
| 24 | 25.935 | d24 | air |  |
| 25 | 44.571 | 6.956 | 1.8061 / 40.73 | element 15 |
| 26 | -51.731 | 2.065 | air |  |
| 27 | -48.333 | 1.444 | 1.65844 / 50.85 | element 16 |
| 28 | 71.489 | 22.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -3.5961E-06 | 2.9811E-09 | -1.436E-12 | -8.3685E-16 |
| 12 | 0 | 2.2997E-06 | 4.6753E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.613 | mm | 0.134 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.9 | mm | 0.0916 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 45.949 | mm | 0.184 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.9 | mm | 0.0916 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 64.071 | mm | 0.256 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.9 | mm | 0.0916 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
