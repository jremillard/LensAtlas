# Zoom lens, 17 elements, 19.046 to 268.996 mm, f/3.59 to 6.83

- lens: US11150450B2/example-5
- source: US11150450B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.046 to 268.996
- f_number: 3.59 to 6.83
- half_field_deg: 36.71 to 3.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, imaging optical device, and digital
device". It has 17 elements and 3 aspheric surfaces. The focal length is 19.046 to 268.996 mm at
f/3.59 to 6.83, with a half field of 36.71 to 3.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 19.046 | 3.587 | 36.706 | 1.873 | 32.748 | 1.576 | 6.714 | 1.955 | 34.991247 |
| 2 | 72.467 | 5.2 | 11.087 | 32.095 | 8.247 | 5.264 | 3.025 | 9.157 | 57.871664 |
| 3 | 268.996 | 6.834 | 3.022 | 71.816 | 1.473 | 6.058 | 2.232 | 1.983 | 92.057399 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.112 | 1.576 | 1.84666 / 23.78 | element 1 |
| 2 | 62.133 | 8.793 | 1.48749 / 70.44 | element 2 |
| 3 | 714.022 | 0.131 | air |  |
| 4 | 76.398 | 5.444 | 1.48749 / 70.44 | element 3 |
| 5 | 352.463 | d5 | air |  |
| 6 | 69.152 | 1.182 | 1.8042 / 46.5 | element 4 |
| 7 | 15.685 | 7.205 | air |  |
| 8 | -46.212 | 1.182 | 1.8042 / 46.5 | element 5 |
| 9 | 56.371 | 1.969 | air |  |
| 10 | 33.885 | 4.462 | 1.84666 / 23.78 | element 6 |
| 11 | -53.509 | 0.915 | air |  |
| 12 | -30.483 | 1.182 | 1.7725 / 49.62 | element 7 |
| 13 | 224.479 | d13 | air |  |
| 14 | 29.735 | 3.32 | 1.58313 / 59.46 | element 8, asphere |
| 15 | -465.847 | 1.778 | air | asphere |
| 16 | infinity | 2.684 | air | stop |
| 17 | 49.974 | 1.182 | 1.84666 / 23.78 | element 9 |
| 18 | 23.841 | 5.589 | 1.497 / 81.61 | element 10 |
| 19 | -33.7 | d19 | air |  |
| 20 | -114.395 | 1.182 | 1.7725 / 49.62 | element 11 |
| 21 | 15.358 | 3.653 | 1.68893 / 31.16 | element 12 |
| 22 | 57.79 | d22 | air | asphere |
| 23 | 118.153 | 3.282 | 1.58913 / 61.25 | element 13 |
| 24 | -32.113 | 0.131 | air |  |
| 25 | 29.147 | 5.392 | 1.54814 / 45.82 | element 14 |
| 26 | -24.215 | 1.313 | 1.92119 / 23.96 | element 15 |
| 27 | -155.747 | d27 | air |  |
| 28 | 556.685 | 1.905 | 1.84666 / 23.78 | element 16 |
| 29 | -67.895 | 1.182 | 1.7725 / 49.62 | element 17 |
| 30 | 37.373 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -2.3513E-05 | -2.5817E-07 | 1.7722E-09 | -1.4504E-11 | -8.8652E-14 |
| 15 | 0 | -6.4556E-06 | -3.1166E-07 | 3.0837E-09 | -3.0365E-11 | 0 |
| 22 | 0 | -8.0842E-06 | 1.7449E-08 | -6.3131E-10 | 3.5034E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.046 | mm | 0.0762 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.992 | mm | 0.14 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 72.467 | mm | 0.29 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 268.996 | mm | 1.08 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
