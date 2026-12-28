# Zoom lens, 16 elements, 12.304 to 98.479 mm, f/4.1

- lens: US10690895B2/example-12
- source: US10690895B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.304 to 98.479
- f_number: 4.1
- half_field_deg: 42.4 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 16 elements and 5 aspheric surfaces. The focal length is 12.304 to 98.479 mm at f/4.1,
with a half field of 42.4 to 6.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.304 | 4.1 | 42.4 | 0.598 | 41.332 | 23.807 | 1.88 | 4.438 |
| 2 | 34.573 | 4.1 | 17.3 | 21.445 | 20.494 | 7.983 | 6.012 | 16.122 |
| 3 | 98.479 | 4.1 | 6.05 | 40.743 | 1.188 | 0.913 | 18.198 | 11.014 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.887 | 2 | 1.85478 / 24.8 | element 1 |
| 2 | 56.556 | 5.991 | 1.497 / 81.61 | element 2 |
| 3 | 323.743 | 0.15 | air |  |
| 4 | 57.323 | 3.99 | 1.497 / 81.61 | element 3 |
| 5 | 192.585 | d5 | air |  |
| 6 | 199.559 | 1.8 | 1.883 / 40.76 | element 4 |
| 7 | 15.042 | 8.44 | air |  |
| 8 | -43.065 | 1.2 | 1.497 / 81.61 | element 5, asphere |
| 9 | 254.272 | 7.448 | 1.85478 / 24.8 | element 6 |
| 10 | -25.917 | 1.346 | air |  |
| 11 | -19.23 | 1.2 | 1.8061 / 40.92 | element 7, asphere |
| 12 | -54.478 | d12 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 23.015 | 6.183 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -70.285 | 0.481 | air | asphere |
| 16 | 74.535 | 5.214 | 1.57099 / 50.8 | element 9 |
| 17 | -37.787 | 1 | 1.83481 / 42.73 | element 10 |
| 18 | -41.275 | 0.501 | air |  |
| 19 | 4240.886 | 1 | 1.90366 / 31.32 | element 11 |
| 20 | 16.865 | 8.185 | 1.497 / 81.61 | element 12 |
| 21 | -27.974 | d21 | air |  |
| 22 | 941.015 | 1 | 1.883 / 40.8 | element 13 |
| 23 | 12.413 | 3.212 | 1.89286 / 20.36 | element 14 |
| 24 | 18.593 | d24 | air |  |
| 25 | 76.706 | 1 | 1.83481 / 42.73 | element 15 |
| 26 | 34.645 | 0.3 | air |  |
| 27 | 27.574 | 6.203 | 1.497 / 81.61 | element 16 |
| 28 | -34.758 | 21.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 5.4219 | 2.888E-05 | -9.5092E-08 | -3.1381E-10 |
| 11 | -0.5456 | 2.2461E-05 | 1.4225E-07 | -1.9185E-10 |
| 12 | -9.0527 | 1.4885E-05 | 4.7628E-08 | -2.2602E-10 |
| 14 | 0 | -7.8664E-06 | 1.8014E-08 | -2.2097E-11 |
| 15 | 0 | 3.0706E-05 | 1.2196E-08 | 1.0207E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.304 | mm | 0.0492 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 21.1 | mm | 0.0844 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 34.573 | mm | 0.138 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.1 | mm | 0.0844 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 98.479 | mm | 0.394 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 21.1 | mm | 0.0844 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
