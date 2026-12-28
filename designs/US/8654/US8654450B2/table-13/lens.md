# Zoom lens, 9 elements, 3.8 to 19 mm, f/1.8 to 2.89

- lens: US8654450B2/table-13
- source: US8654450B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 19
- f_number: 1.8 to 2.89
- half_field_deg: 34.17 to 7.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zooms lens system and photographing
apparatus including the same". It has 9 elements and 3 aspheric surfaces. The focal length is 3.8 to
19 mm at f/1.8 to 2.89, with a half field of 34.17 to 7.11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 3.8 | 1.8 | 34.1673 | 0.65 | 14.2397 | 6.0605 | 3.3394 |
| 2 | 11.4 | 2.5337 | 11.6445 | 10.3651 | 4.5246 | 2.9765 | 6.3933 |
| 3 | 19 | 2.8882 | 7.1099 | 13.7897 | 1.1 | 1.5 | 7.8699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.2159 | 0.65 | 1.8052 / 25.4564 | element 1 |
| 2 | 8.5749 | 3.1022 | air |  |
| 3 | infinity | 5.5 | 1.9229 / 20.8804 |  |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 5.5 | 1.9229 / 20.8804 |  |
| 6 | infinity | 0.1 | air |  |
| 7 | 25.6673 | 2.8074 | 1.6226 / 58.164 | element 2, asphere |
| 8 | -14.5433 | d8 | air |  |
| 9 | -20.9081 | 0.65 | 1.788 / 47.4938 | element 3 |
| 10 | 11.6354 | 0.8023 | air |  |
| 11 | -1983.3472 | 0.65 | 1.618 / 63.3959 | element 4 |
| 12 | 7.3982 | 1.5035 | 1.9229 / 20.8804 | element 5 |
| 13 | 17.4359 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 9.3194 | 2.619 | 1.6237 / 47.0507 | element 6 |
| 16 | -9.2643 | 0.8 | 1.9037 / 31.315 | element 7 |
| 17 | 433.215 | d17 | air |  |
| 18 | 4.8836 | 3.5 | 1.618 / 63.3959 | element 8 |
| 19 | -46.7906 | 0.8102 | air |  |
| 20 | -66.5138 | 1.5 | 1.817 / 24.2 | element 9, asphere |
| 21 | 8.4994 | d21 | air | asphere |
| 22 | infinity | 2.12 | 1.5168 / 64.1983 |  |
| 23 | infinity | 1.7758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.0378 | -1.8769E-05 | -1.2055E-07 | 3.7602E-09 | -3.5628E-11 |
| 20 | 9.592 | -2.7118E-03 | 2.9174E-05 | 7.611E-06 | -5.7194E-07 |
| 21 | -0.8993 | 6.2694E-04 | 1.2819E-04 | 3.6054E-05 | -1.1367E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 11.4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- Zoom lens with wide-angle, middle and telephoto positions.
