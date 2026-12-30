# Zoom lens, 14 elements, 7.27 to 34.9 mm, f/2.4 to 3.5

- lens: US7177092B2/example-3
- source: US7177092B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.27 to 34.9
- f_number: 2.4 to 3.5
- half_field_deg: 39.19 to 9.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Wide-angle, high-zoom-ratio zoom lens". It has
14 elements and 3 aspheric surfaces. The focal length is 7.27 to 34.9 mm at f/2.4 to 3.5, with a
half field of 39.19 to 9.27 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d18 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.27 | 2.4 | 39.19 | 0.56078 | 26.11792 | 7.32085 | 3.26737 | 2.57946 | 1.20788 |
| 2 | 15.8 | 2.94 | 19.59 | 12.6173 | 11.29236 | 0.89591 | 6.51304 | 3.15765 | 3.49336 |
| 3 | 34.9 | 3.5 | 9.27 | 28.38006 | 1.6 | 0.8 | 10.81004 | 5.84548 | 3.63927 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.6139 | 2.3 | 1.84666 / 23.78 | element 1 |
| 2 | 44.6075 | 4.4786 | 1.72916 / 54.68 | element 2 |
| 3 | 139.8235 | 0.2 | air |  |
| 4 | 54.6768 | 3.6987 | 1.48749 / 70.23 | element 3 |
| 5 | 424.5002 | d5 | air |  |
| 6 | 125.5236 | 1.7 | 1.7725 / 49.6 | element 4 |
| 7 | 10.8001 | 4.2447 | air |  |
| 8 | 29.7557 | 1.5 | 1.48749 / 70.23 | element 5 |
| 9 | 13.3352 | 4.9094 | air | asphere |
| 10 | -21.4004 | 1 | 1.497 / 81.54 | element 6 |
| 11 | 20.1217 | 4.2899 | 1.834 / 37.16 | element 7 |
| 12 | -56.7651 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 16.0065 | 4 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -335.7378 | 5.0507 | air | asphere |
| 16 | 67.2996 | 1 | 1.84666 / 23.78 | element 9 |
| 17 | 11.5559 | 4.3144 | 1.497 / 81.54 | element 10 |
| 18 | -19.7596 | d18 | air |  |
| 19 | 20.3691 | 4.0249 | 1.84666 / 23.78 | element 11 |
| 20 | -13.0853 | 1 | 1.801 / 34.97 | element 12 |
| 21 | 9.4645 | d21 | air |  |
| 22 | 10.3538 | 4.3519 | 1.497 / 81.54 | element 13 |
| 23 | -25.4846 | 1.7726 | 1.84666 / 23.78 | element 14 |
| 24 | -162.1488 | d24 | air |  |
| 25 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 27 | infinity | 0.8 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -6.7746E-05 | -1.4541E-07 | -2.4739E-09 | -1.7304E-11 |
| 14 | 0 | 9.9017E-06 | 8.1793E-07 | -1.0604E-08 | 1.4797E-10 |
| 15 | 0 | 7.5716E-05 | 8.1779E-07 | -6.934E-09 | 1.3677E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.27 | mm | 0.0291 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 34.9 | mm | 0.14 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
