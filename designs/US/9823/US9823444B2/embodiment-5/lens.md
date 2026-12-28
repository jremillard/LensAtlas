# Wide-angle lens, 5 elements, 1.968 mm, f/2.4

- lens: US9823444B2/embodiment-5
- source: US9823444B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.968
- f_number: 2.4
- half_field_deg: 69.99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 7 aspheric surfaces. The focal length is 1.968 mm at f/2.4,
with a half field of 69.99 degrees.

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
- Half field: 69.9939 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.5451 | 2.43808 | 1.565 / 58 | element 1, conic |
| 2 | 3.17339 | 1.793157 | air | asphere |
| 3 | 16.94447 | 1.30691 | 1.565 / 58 | element 2, asphere |
| 4 | 2.38963 | 0.886892 | air | asphere |
| 5 | 4.25739 | 6.39623 | 1.808088 / 25.0505 | element 3 |
| 6 | 3.97627 | 0.177141 | air |  |
| 7 | infinity | 0.05 | air | stop |
| 8 | 5.32591 | 1.177915 | 1.565 / 58 | element 4, asphere |
| 9 | -3.78655 | 0.05 | air | asphere |
| 10 | 4.04502 | 3.080789 | 1.565 / 58 | element 5, asphere |
| 11 | -12.8138 | 1 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 1.864961 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 50 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.242721 | -2.28313E-03 | -1.55345E-04 | -3.91726E-06 | -5.26733E-08 | 9.22023E-09 | -4.34755E-09 |
| 3 | 0.9009 | 1.03367E-04 | -3.22202E-05 | -2.54393E-06 | -2.37618E-07 | 1.15223E-09 | 2.82389E-09 |
| 4 | -0.256841 | 1.67576E-03 | 3.84566E-04 | -1.22292E-04 | -1.11653E-05 | 1.38526E-15 | 3.30865E-18 |
| 8 | -10.468926 | -4.85202E-03 | 3.42826E-03 | -6.01118E-03 | 1.46335E-03 | 7.86621E-19 | 4.69878E-21 |
| 9 | 0.780005 | -4.32724E-03 | -2.31286E-03 | 8.31799E-04 | -7.46501E-04 | -2.21631E-18 | -2.29935E-20 |
| 10 | 1.813241 | -8.3763E-04 | -1.89667E-04 | -2.29379E-04 | 4.00638E-06 | 1.2017E-16 | 1.19888E-18 |
| 11 | -48.58631 | 6.62766E-03 | 1.24279E-03 | -2.29052E-05 | 2.09621E-05 | -8.18231E-17 | -1.67951E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.96828 | mm | 0.00787 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.81837 | mm | 0.0465 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.07315 | mm | 0.0406 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.03423 | mm | 0.0643 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.09624 | mm | 0.0328 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.80843 | mm | 0.0465 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- **Doubtful value** `f_element3` (calculated 8.12745): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
