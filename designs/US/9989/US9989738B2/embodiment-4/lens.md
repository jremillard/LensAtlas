# Wide-angle lens, 7 elements, 3.684 mm, f/1.4

- lens: US9989738B2/embodiment-4
- source: US9989738B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.684
- f_number: 1.4
- half_field_deg: 87.49
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 8 aspheric surfaces. The focal length is 3.684 mm at f/1.4,
with a half field of 87.49 degrees.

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
- Half field: 87.4852 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.0869451 | 1.712 | 1.702 / 41.15 | element 1 |
| 2 | 8.986508926 | 6.349 | air |  |
| 3 | -27.97935996 | 1.942 | 1.564 / 60.67 | element 2 |
| 4 | 8.705340157 | 1.702 | air |  |
| 5 | 21.8770509 | 17.922 | 1.65 / 21.4 | element 3, asphere |
| 6 | -26.15707683 | 0.601 | air | asphere |
| 7 | infinity | -0.227 | air | stop |
| 8 | 9.114678753 | 3.92 | 1.565 / 58 | element 4, asphere |
| 9 | -7.830556277 | 1.136 | air | asphere |
| 10 | -11.78727651 | 1.248 | 1.65 / 21.4 | element 5, asphere |
| 11 | 5.114525009 | 0.534 | air | asphere |
| 12 | 8.851384767 | 3.05 | 1.565 / 58 | element 6, asphere |
| 13 | -22.85141918 | 0.913 | air | asphere |
| 14 | 21.39584846 | 2.517 | 1.723 / 37.994 | element 7 |
| 15 | -19.01470236 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 5.394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 5.571672 | 5.577569E-06 | -2.508372E-08 | -7.45015E-10 | -8.868128E-11 |
| 6 | -50 | -1.443939E-04 | 5.02716E-06 | -1.618474E-07 | 1.968029E-09 |
| 8 | 0.7322888 | 4.856375E-05 | -3.116934E-06 | -2.039761E-08 | 2.993186E-09 |
| 9 | -11.66404 | 2.967017E-04 | -2.086096E-05 | 1.009891E-06 | -1.441609E-08 |
| 10 | -49.17239 | -7.009185E-04 | -8.000571E-06 | 1.225932E-06 | -3.390847E-08 |
| 11 | -4.212033 | -1.561099E-04 | 1.145895E-05 | 1.117148E-06 | -4.153877E-08 |
| 12 | -18.16267 | 6.976806E-04 | -3.527035E-05 | 3.365343E-06 | -7.660771E-08 |
| 13 | 11.59021 | 3.936844E-04 | 1.334116E-05 | 2.175558E-07 | 4.880462E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6845 | mm | 0.0147 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.974 | mm | 0.128 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.52 | mm | 0.0922 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.326 | mm | 0.171 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.11 | mm | 0.0649 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.287 | mm | 0.0423 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.663 | mm | 0.0933 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 14.224 | mm | 0.114 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -5.33237): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 1% difference for
  high-dispersion material).
