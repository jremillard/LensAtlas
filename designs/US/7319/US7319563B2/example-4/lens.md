# Zoom lens, 6 elements, 5.9 to 17.33 mm, f/2.89 to 5.13

- lens: US7319563B2/example-4
- source: US7319563B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 17.33
- f_number: 2.89 to 5.13
- half_field_deg: 31.8 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, imaging
device and camera". It has 6 elements and 5 aspheric surfaces. The focal length is 5.9 to 17.33 mm
at f/2.89 to 5.13, with a half field of 31.8 to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.9 | 2.89 | 31.8 | 16.744 | 3.189 | 3.962 | 0.631795 |
| 2 | 10.03 | 3.58 | 19.73 | 6.256 | 6.728 | 4.135 | 0.628674 |
| 3 | 17.33 | 5.13 | 11.5 | 1.418 | 15.409 | 2.036 | 0.599911 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.511 | 1.5 | 1.80431 / 40.9 | element 1 |
| 2 | 5.806 | 1.5 | air | asphere |
| 3 | 9.507 | 1.8 | 1.84666 / 23.8 | element 2 |
| 4 | 27.675 | d4 | air |  |
| 5 | infinity | 0.9 | air | stop |
| 6 | 5.03 | 2.35 | 1.80431 / 40.9 | element 3, asphere |
| 7 | -5.078 | 0.5 | 1.69895 / 30 | element 4 |
| 8 | 3.875 | 0.9 | 1.60602 / 57.4 | element 5 |
| 9 | 5.413 | d9 | air | asphere |
| 10 | 23.79 | 1.5 | 1.66547 / 55.2 | element 6, asphere |
| 11 | -30.771 | d11 | air | asphere |
| 12 | infinity | 2.04 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.00722 | 2.47566E-04 | 4.57964E-06 | -1.24877E-07 | 1.63209E-09 | 8.59814E-15 | -1.06852E-14 |
| 6 | -0.898696 | 6.70963E-04 | 4.50742E-05 | -9.61013E-06 | 5.80743E-07 | 0 | 0 |
| 9 | 0 | 3.07029E-03 | 3.63863E-04 | -2.99534E-05 | 1.92812E-06 | 0 | 0 |
| 10 | 0 | -3.51882E-04 | 2.9536E-05 | -6.8473E-06 | 6.65408E-07 | -3.57054E-08 | 7.79628E-10 |
| 11 | 0 | -1.06993E-04 | -1.66862E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 10.03 | mm | 0.0401 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 17.33 | mm | 0.0693 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
