# Zoom lens, 12 elements, 5.04 to 52.41 mm, f/2.85 to 2.84

- lens: US9188770B2/example-3
- source: US9188770B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04 to 52.41
- f_number: 2.85 to 2.84
- half_field_deg: 38.39 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 4 aspheric surfaces. The focal length is 5.04 to 52.41 mm at
f/2.85 to 2.84, with a half field of 38.39 to 4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 2.85 | 38.39 | 0.84 | 26.87 | 2.25 | 2.79 | 4.17 |
| 2 | 16.25 | 2.85 | 12.755 | 9.68 | 10.97 | 4.97 | 5.73 | 2.71 |
| 3 | 52.41 | 2.84 | 3.995 | 17.33 | 1.35 | 6.32 | 8.71 | 1.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.959 | 0.83 | 1.92286 / 20.88 | element 1 |
| 2 | 27.869 | 4 | 1.497 / 81.61 | element 2 |
| 3 | -351.994 | 0.15 | air |  |
| 4 | 21.575 | 2.4 | 1.59282 / 68.63 | element 3 |
| 5 | 71.413 | d5 | air |  |
| 6 | -172.991 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 9.158 | 3.2 | air |  |
| 8 | -17.425 | 0.4 | 1.7433 / 49.33 | element 5 |
| 9 | 19.511 | 0.3 | air | asphere |
| 10 | 19.02 | 1.65 | 1.94595 / 17.98 | element 6 |
| 11 | -130.076 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 10.945 | 2.58 | 1.7433 / 49.33 | element 7, asphere |
| 14 | -36.192 | 0.1 | air | asphere |
| 15 | 10.654 | 1.7 | 1.51633 / 64.14 | element 8 |
| 16 | 36.952 | 0.4 | 1.8081 / 22.76 | element 9 |
| 17 | 7.957 | 1.7 | air |  |
| 18 | 64.297 | 1.96 | 1.497 / 81.54 | element 10 |
| 19 | -11.42 | d19 | air |  |
| 20 | 200 | 0.4 | 1.51633 / 64.14 | element 11 |
| 21 | 8.05 | d21 | air |  |
| 22 | 41.283 | 2 | 1.53071 / 55.6 | element 12 |
| 23 | -14.148 | d23 | air | asphere |
| 24 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -3.95226E-05 | 3.66462E-07 | 0 |
| 13 | 0 | -6.71053E-05 | 4.99533E-07 | -1.73747E-09 |
| 14 | 0 | 1.98622E-04 | 0 | 0 |
| 23 | 0 | 3.86035E-04 | -3.40258E-07 | -3.8988E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.25 | mm | 0.065 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 52.41 | mm | 0.21 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
