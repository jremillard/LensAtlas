# Zoom lens, 16 elements, 20.61 to 48.39 mm, f/4.1

- lens: US12831103B2/table-2
- source: US12831103B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 48.39
- f_number: 4.1
- half_field_deg: 43.69 to 24.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements and 3 aspheric surfaces. The focal length is 20.61 to 48.39 mm at f/4.1,
with a half field of 43.69 to 24.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d10 | d14 | d17 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 4.1 | 43.69 | 23.75 | 5.04 | 2.6 | 11.66 | 12.78 |
| 2 | 33 | 4.1 | 33.25 | 7.98 | 10.63 | 12.78 | 6.3 | 18.14 |
| 3 | 48.39 | 4.1 | 24.09 | 2.59 | 5.84 | 22.96 | 1.05 | 23.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.404 | 1.5 | 2.00100 / 29.1 | element 1 |
| 2 | 19.584 | 7.3 | air |  |
| 3 | 198.185 | 1.3 | 1.59282 / 68.6 | element 2 |
| 4 | 39.571 | 3.87 | air |  |
| 5 | -113.867 | 1.2 | 1.49700 / 81.5 | element 3 |
| 6 | 24.514 | 5.38 | 1.91082 / 35.2 | element 4 |
| 7 | 95.965 | d7 | air |  |
| 8 | -76.671 | 1 | 1.85478 / 24.8 | element 5 |
| 9 | 84.843 | 4.45 | 1.85150 / 40.8 | element 6 |
| 10 | -41.739 | d10 | air |  |
| 11 | 25.047 | 1 | 1.83481 / 42.7 | element 7 |
| 12 | 15.346 | 8.52 | 1.59522 / 67.7 | element 8 |
| 13 | -99.784 | 1.03 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | -35.351 | 0.8 | 1.80400 / 46.5 | element 9 |
| 16 | 31.393 | 1.99 | 1.92286 / 20.9 | element 10 |
| 17 | 165.712 | d17 | air |  |
| 18 | -1029.479 | 2.83 | 1.49700 / 81.5 | element 11 |
| 19 | -25.457 | 0.15 | air |  |
| 20 | 17.370 | 1.2 | 1.91082 / 35.2 | element 12 |
| 21 | 13.009 | 8.31 | 1.49700 / 81.5 | element 13 |
| 22 | -36.445 | 0.84 | air |  |
| 23 | -69.710 | 2 | 1.85400 / 40.4 | element 14, asphere |
| 24 | 26.620 | d24 | air | asphere |
| 25 | -422.142 | 7.4 | 1.48749 / 70.2 | element 15 |
| 26 | -28.946 | 2.42 | air |  |
| 27 | -59.052 | 1 | 1.98612 / 16.5 | element 16 |
| 28 | -201.430 | 12.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | 2.3915E-07 | 2.26158E-09 | -6.8317E-11 | 0 | 0 |
| 23 | 0 | -8.6588E-06 | -1.40706E-07 | 8.04703E-10 | 0 | 0 |
| 24 | -2.07769 | 3.72658E-05 | -1.22272E-07 | 6.54331E-10 | -7.63019E-13 | 2.70504E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.18 | mm | 0.0103 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 33 | mm | 0.132 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.18 | mm | 0.0165 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 48.39 | mm | 0.194 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.18 | mm | 0.0242 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
