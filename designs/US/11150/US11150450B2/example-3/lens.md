# Zoom lens, 17 elements, 19.054 to 269.023 mm, f/3.59 to 6.83

- lens: US11150450B2/example-3
- source: US11150450B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.054 to 269.023
- f_number: 3.59 to 6.83
- half_field_deg: 36.7 to 3.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, imaging optical device, and digital
device". It has 17 elements and 3 aspheric surfaces. The focal length is 19.054 to 269.023 mm at
f/3.59 to 6.83, with a half field of 36.7 to 3.02 degrees. The table gives 3 positions.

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
| 1 | 19.054 | 3.587 | 36.696 | 2.195 | 31.024 | 1.576 | 6.519 | 1.946 | 33.367006 |
| 2 | 72.454 | 5.2 | 11.089 | 34.75 | 8.704 | 5.236 | 2.859 | 6.874 | 57.960121 |
| 3 | 269.023 | 6.834 | 3.021 | 74.033 | 1.313 | 5.683 | 2.411 | 1.979 | 86.912891 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.416 | 1.576 | 1.84666 / 23.78 | element 1 |
| 2 | 81.018 | 9.202 | 1.48749 / 70.44 | element 2 |
| 3 | -631.073 | 0.131 | air |  |
| 4 | 72.794 | 6.373 | 1.497 / 81.61 | element 3 |
| 5 | 237.399 | d5 | air |  |
| 6 | 73.84 | 1.182 | 1.8042 / 46.5 | element 4 |
| 7 | 16.196 | 8.369 | air |  |
| 8 | -36.393 | 1.182 | 1.8042 / 46.5 | element 5 |
| 9 | 70.91 | 0.131 | air |  |
| 10 | 33.577 | 5.503 | 1.84666 / 23.78 | element 6 |
| 11 | -43.002 | 2.194 | air |  |
| 12 | -24.829 | 1.182 | 1.7725 / 49.62 | element 7 |
| 13 | -728.871 | d13 | air |  |
| 14 | 20.895 | 3.932 | 1.58313 / 59.46 | element 8, asphere |
| 15 | 107.358 | 2.765 | air | asphere |
| 16 | infinity | 1.875 | air | stop |
| 17 | 62.543 | 1.182 | 1.84666 / 23.78 | element 9 |
| 18 | 21.979 | 5.59 | 1.497 / 81.61 | element 10 |
| 19 | -28.59 | d19 | air |  |
| 20 | -107.103 | 1.182 | 1.7725 / 49.62 | element 11 |
| 21 | 14.42 | 3.631 | 1.68893 / 31.16 | element 12 |
| 22 | 56.596 | d22 | air | asphere |
| 23 | 181.524 | 2.952 | 1.72342 / 37.99 | element 13 |
| 24 | -35.387 | 0.131 | air |  |
| 25 | 22.815 | 5.173 | 1.48749 / 70.44 | element 14 |
| 26 | -32.56 | 1.313 | 1.84666 / 23.78 | element 15 |
| 27 | -565.582 | d27 | air |  |
| 28 | 229.926 | 1.966 | 1.80518 / 25.46 | element 16 |
| 29 | -62.513 | 1.182 | 1.7725 / 49.62 | element 17 |
| 30 | 31.846 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | 8.3141E-06 | 2.6197E-07 | -2.3415E-09 | 2.7561E-11 | -4.8706E-14 |
| 15 | 0 | 4.0478E-05 | 2.691E-07 | -1.4156E-09 | 2.0868E-11 | 0 |
| 22 | 0 | -8.5868E-06 | 1.4215E-08 | -7.7408E-10 | 4.8772E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.054 | mm | 0.0762 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.369 | mm | 0.133 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 72.454 | mm | 0.29 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 269.023 | mm | 1.08 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
