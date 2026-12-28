# Zoom lens, 8 elements, 4.51 to 20.51 mm, f/3.49 to 6.5

- lens: US8953252B2/example-1
- source: US8953252B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.51 to 20.51
- f_number: 3.49 to 6.5
- half_field_deg: 40.09 to 10.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 5 aspheric surfaces. The focal length is 4.51 to 20.51 mm at f/3.49 to
6.5, with a half field of 40.09 to 10.26 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.51 | 3.49 | 40.09 | 0.3 | 10.4 | 3.74 | 3.97 |
| 2 | 12.39 | 5.55 | 16.755 | 5.29 | 3.91 | 11.99 | 2.63 |
| 3 | 33.72 | 6.5 | 6.19 | 15.66 | 0.1 | 15.26 | 3 |
| 4 | 7.9 | 4.77 | 26.37 | 0.78 | 5.87 | 9.2 | 2.79 |
| 5 | 20.51 | 6.5 | 10.255 | 10.01 | 2.13 | 15.31 | 2.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.468 | 0.7 | 1.63493 / 23.9 | element 1 |
| 2 | 11.322 | 0.1 | air |  |
| 3 | 11.841 | 2.62 | 1.53071 / 55.69 | element 2 |
| 4 | -244.182 | d4 | air |  |
| 5 | -147.785 | 0.29 | 1.788 / 47.37 | element 3 |
| 6 | 5.078 | 1.81 | air |  |
| 7 | 61.353 | 0.6 | 1.53071 / 55.69 | element 4, asphere |
| 8 | 6.13 | 0.1 | air |  |
| 9 | 6.415 | 1.67 | 1.63493 / 23.9 | element 5 |
| 10 | 39.748 | d10 | air | asphere |
| 11 | infinity | 0.2 | air | stop |
| 12 | 3.336 | 1.32 | 1.58313 / 59.38 | element 6, asphere |
| 13 | -15.912 | 0.1 | air |  |
| 14 | 6.7 | 0.7 | 1.63493 / 23.9 | element 7 |
| 15 | 2.712 | d15 | air | asphere |
| 16 | -119.29 | 1.25 | 1.53071 / 55.69 | element 8 |
| 17 | -9.547 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.76559E-04 | -2.73396E-06 | 8.43045E-07 |
| 10 | 0 | -6.62891E-04 | 0 | 0 |
| 12 | 0 | -2.32754E-03 | -2.99006E-04 | 0 |
| 15 | 0 | 2.1806E-03 | 0 | 0 |
| 17 | 0 | 6.17223E-04 | -1.10727E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51 | mm | 0.018 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.39 | mm | 0.0496 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 33.72 | mm | 0.135 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 7.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 20.51 | mm | 0.082 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
