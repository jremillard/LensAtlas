# Wide-angle lens, 5 elements, 6 mm, f/1.6

- lens: US11385445B2/example-1
- source: US11385445B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent
"Single-focus lens system and camera". It has 5 elements and 6 aspheric surfaces. The focal length
is 6 mm at f/1.6, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.9984 | 2.0473 | 1.80998 / 40.9 | element 1, asphere |
| 2 | 3.5491 | 3.4891 | air | asphere |
| 3 | -6.1717 | 3.2659 | 1.68948 / 31 | element 2, asphere |
| 4 | -6.2468 | 1.9333 | air | asphere |
| 5 | infinity | 2.024 | air | stop |
| 6 | 6.3303 | 5.5988 | 1.618 / 63.4 | element 3 |
| 7 | -9.7381 | 0.6958 | air |  |
| 8 | -6.2704 | 0.9386 | 1.94595 / 18 | element 4 |
| 9 | -19.504 | 0.6784 | air |  |
| 10 | 7.5595 | 2.7994 | 1.55332 / 71.7 | element 5, asphere |
| 11 | 120.2816 | 0 | air | asphere |
| 12 | infinity | 0.35 | air |  |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 3.8833 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.07482 | -2.59349E-03 | -6.52845E-05 | 3.00582E-06 | 2.6497E-07 | -1.38263E-08 | 1.68143E-10 | 4.23332E-13 |
| 2 | -2.08231 | -3.08738E-03 | 5.61324E-05 | -9.17779E-05 | 2.67058E-05 | -3.35873E-06 | 2.1077E-07 | -5.23405E-09 |
| 3 | 3.14225 | 4.58808E-04 | -3.64809E-05 | 1.59276E-05 | 2.2451E-06 | -3.90622E-07 | 4.71993E-08 | 5.86261E-10 |
| 4 | 0.729564 | 2.23941E-04 | -1.68856E-05 | 4.94818E-06 | -4.16775E-07 | 2.92135E-08 | 4.43208E-11 | -5.92285E-11 |
| 10 | -1.78103 | -6.04861E-04 | -7.11562E-06 | -1.20568E-06 | -1.92762E-07 | -9.26805E-09 | 2.22427E-09 | -7.45804E-11 |
| 11 | 0 | -1.10839E-03 | 2.38457E-05 | -2.9379E-06 | -2.35991E-08 | 8.07284E-09 | -3.2219E-10 | 1.73955E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.0001 | mm | 0.024 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.5657 | mm | 0.0713 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
