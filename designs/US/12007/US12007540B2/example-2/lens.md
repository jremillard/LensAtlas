# Zoom lens, 17 elements, 72.141 to 291.428 mm, f/4.12 to 5.77

- lens: US12007540B2/example-2
- source: US12007540B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.141 to 291.428
- f_number: 4.12 to 5.77
- half_field_deg: 10.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 2 aspheric surfaces. The focal length is 72.141 to 291.428 mm at f/4.12 to 5.77, with a
half field of 10.8 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.141 | 4.12 | 10.8 | 2 | 19.259 | 13.766 | 2.443 | 3.081 |
| 2 | 127.921 | 5.01 | 6.2 | 24.025 | 7.396 | 7.11 | 9.099 | 14.634 |
| 3 | 291.428 | 5.77 | 2.8 | 71.073 | 1.593 | 14.533 | 1.676 | 32.795 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.01465 | 2 | 1.6398 / 34.47 | element 1 |
| 2 | 82.60449 | 5.816 | 1.48749 / 70.44 | element 2 |
| 3 | -1715.53128 | 0.15 | air |  |
| 4 | 101.37001 | 4.537 | 1.4139 / 100.82 | element 3 |
| 5 | 2079.05214 | d5 | air |  |
| 6 | 55.79937 | 1 | 1.804 / 46.53 | element 4 |
| 7 | 33.51107 | 5.539 | 1.51633 / 64.14 | element 5 |
| 8 | -109.91376 | 3.184 | air |  |
| 9 | -749.86211 | 1.01 | 1.804 / 46.53 | element 6 |
| 10 | 16.05746 | 4.358 | 1.84666 / 23.78 | element 7 |
| 11 | 35.66158 | 3.95 | air |  |
| 12 | -30.59571 | 1 | 1.83481 / 42.74 | element 8 |
| 13 | -367.07563 | d13 | air |  |
| 14 | 35.18587 | 4.675 | 1.51633 / 64.06 | element 9, asphere |
| 15 | -122.22637 | 0.15 | air | asphere |
| 16 | 47.09115 | 1 | 1.68893 / 31.07 | element 10 |
| 17 | 22.01883 | 7.01 | 1.497 / 81.54 | element 11 |
| 18 | -42.9136 | 2 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 31.67685 | 1 | 1.83481 / 42.74 | element 12 |
| 21 | 18.7766 | 4.325 | 1.618 / 63.33 | element 13 |
| 22 | 352.49047 | d22 | air |  |
| 23 | 37.09716 | 1 | 1.8515 / 40.78 | element 14 |
| 24 | 13.94985 | 3.067 | air |  |
| 25 | -986.30972 | 1.01 | 1.51633 / 64.14 | element 15 |
| 26 | 12.31791 | 2.673 | 1.64769 / 33.79 | element 16 |
| 27 | 40.71083 | d27 | air |  |
| 28 | -67.80415 | 2.735 | 1.58144 / 40.75 | element 17 |
| 29 | -32.14071 | 32.609 | air |  |
| 30 | infinity | 2.85 | 1.54763 / 54.99 |  |
| 31 | infinity | 1.132 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -6.9197039E-06 | 3.1529754E-07 | -8.1246276E-09 | -4.4927075E-09 | 3.8362924E-10 | 7.0468495E-12 | -1.6779529E-12 |
| 15 | 0 | 6.5219336E-06 | 4.0780655E-07 | -4.3136424E-08 | -6.4873191E-10 | 3.0302497E-10 | -5.2661685E-12 | -1.1131712E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.141 | mm | 0.289 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 127.921 | mm | 0.512 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 291.428 | mm | 1.17 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
