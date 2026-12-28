# Miniature camera lens, 6 elements, 3.41 mm, f/1.6

- lens: US9348114B2/table-21
- source: US9348114B2
- example: Table 21, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 1.6
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.41 mm at
f/1.6, with a half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.44435 | 0.641203 | 1.565 / 54.5 | element 1, asphere |
| 2 | -2.7238 | 0.05 | air | asphere |
| 3 | 1.75077 | 0.607991 | 1.514 / 56.8 | element 2, asphere |
| 4 | 1.8455 | 0.18158 | air | asphere |
| 5 | infinity | 0.513609 | air | stop |
| 6 | -18.2384 | 0.3 | 1.64 / 23.3 | element 3, asphere |
| 7 | 8.26991 | 0.204738 | air | asphere |
| 8 | -22.1908 | 1.658505 | 1.565 / 58 | element 4, asphere |
| 9 | -2.14953 | 0.05 | air | asphere |
| 10 | 16.04831 | 1.13701 | 1.565 / 58 | element 5, asphere |
| 11 | -1.15581 | 0.130576 | air | asphere |
| 12 | 7.96263 | 0.329668 | 1.607 / 26.6 | element 6, asphere |
| 13 | 0.83186 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.383433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -30.283821 | 4.67123E-03 | -4.90271E-04 | 1.9718E-04 | 1.25533E-05 | 0 | 0 |
| 2 | -11.036674 | 5.03166E-04 | 2.32672E-03 | -5.63876E-04 | 1.40065E-04 | 0 | 0 |
| 3 | 0.080969 | -3.93643E-02 | 1.25249E-02 | -4.20858E-03 | 1.81054E-03 | 0 | 0 |
| 4 | -0.431337 | -1.25856E-01 | 7.29069E-02 | -4.04386E-02 | 9.12356E-03 | 0 | 0 |
| 6 | -50 | -6.90487E-02 | -2.0666E-02 | 3.04592E-03 | -1.037E-02 | 0 | 0 |
| 7 | 26.569462 | -6.01076E-03 | -3.02137E-03 | -5.26965E-04 | -2.54771E-04 | 0 | 0 |
| 8 | 35.086989 | 1.02717E-02 | 3.92766E-03 | -1.4949E-03 | -2.97257E-05 | 0 | 0 |
| 9 | -0.325961 | -6.4839E-03 | -3.86372E-04 | -9.04322E-04 | 1.68613E-04 | 0 | 0 |
| 10 | -37.032714 | 1.09364E-02 | 1.39802E-03 | -8.05563E-04 | 5.47966E-05 | 2.29782E-05 | -4.35436E-06 |
| 11 | -8.512798 | 1.15922E-02 | 1.03579E-04 | 9.26978E-05 | -7.19812E-05 | -9.07611E-06 | 7.82106E-07 |
| 12 | -50 | -4.7147E-02 | 5.6781E-03 | 5.73099E-04 | -1.21133E-04 | -2.67642E-05 | 9.04593E-07 |
| 13 | -4.901484 | -2.80659E-02 | 3.16122E-03 | -2.56016E-04 | -9.3635E-06 | -7.92063E-06 | 9.63749E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4098 | mm | 0.0136 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.976 | mm | 0.0878 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.874 | mm | 0.167 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.851 | mm | 0.0708 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.955 | mm | 0.0156 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.558 | mm | 0.0125 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 2.3876 | mm | 0.0478 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, conic constants, aspheric terms.
- **Doubtful value** `ih` (calculated 2.43707): the printed height is that without distortion.
