# Wide-angle lens, 7 elements, 0.9 mm, f/2

- lens: US10698180B2/embodiment-9
- source: US10698180B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.9
- f_number: 2
- half_field_deg: 94.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 7 elements and 8 aspheric surfaces. The focal
length is 0.9 mm at f/2, with a half field of 94.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.466 | 1.2 | 1.904 / 31.4 | element 1 |
| 2 | 3.627 | 2.279 | air |  |
| 3 | -6.537 | 0.977 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.667 | 1.475 | air | asphere |
| 5 | 10.706 | 3 | 1.639 / 23.5 | element 3, asphere |
| 6 | -3.436 | 0.678 | air | asphere |
| 7 | infinity | 0.143 | air | stop |
| 8 | 50.001 | 1.23 | 1.804 / 46.6 | element 4 |
| 9 | -15.04 | 0.163 | air |  |
| 10 | infinity | -0.008 | air |  |
| 11 | 3.178 | 0.888 | 1.639 / 23.5 | element 5, asphere |
| 12 | 0.708 | 0.03 | 1.485 / 53.2 | element 6, asphere |
| 13 | 0.709 | 3.323 | 1.544 / 55.9 | element 7, asphere |
| 14 | -1.809 | 0.2 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.526 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -98 | 2.1285E-02 | -3.3882E-03 | 2.3592E-04 | -6.1494E-06 | 0 |
| 4 | -0.26569 | 5.5898E-02 | 9.8431E-03 | -4.0329E-03 | -6.2661E-04 | 0 |
| 5 | -10.854 | -2.0796E-03 | -1.5239E-03 | 4.4901E-04 | -7.178E-04 | 0 |
| 6 | -0.56358 | -6.9445E-03 | -2.8605E-03 | 1.2738E-03 | -1.9431E-04 | 0 |
| 11 | 3.8554 | -3.8406E-02 | -7.7133E-03 | 2.5489E-03 | -2.2024E-03 | 0 |
| 12 | -0.94585 | 2.4603E-02 | -1.662E-01 | 1.2648E-01 | -4.4024E-02 | 5.5314E-03 |
| 13 | -0.80958 | 6.3801E-02 | -3.5228E-01 | 2.5075E-01 | -8.2616E-02 | 8.3797E-03 |
| 14 | -5.6307 | -4.8471E-02 | 2.1776E-02 | -6.0653E-03 | 6.9982E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.05 | mm | 0.0484 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.44 | mm | 0.0355 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.5 | mm | 0.116 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.66 | mm | 0.0133 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
