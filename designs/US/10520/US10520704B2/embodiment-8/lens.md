# Camera lens, 6 elements, 5.99 mm, f/1.65

- lens: US10520704B2/embodiment-8
- source: US10520704B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 1.65
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image capturing
apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length is
5.99 mm at f/1.65, with a half field of 28.8 degrees.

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
- Half field: 28.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5 | 1.4 | 1.569 / 56 | element 1 |
| 2 | 3.722 | 2.589 | air |  |
| 3 | -2.554 | 1 | 1.639 / 23.5 | element 2, asphere |
| 4 | -5 | 0.1 | air | asphere |
| 5 | 30.454 | 2.855 | 1.804 / 46.5 | element 3 |
| 6 | -7.381 | 0.158 | air |  |
| 7 | infinity | -0.078 | air | stop |
| 8 | 13.59 | 1.5 | 1.534 / 55.9 | element 4, asphere |
| 9 | -84.481 | 1.391 | air | asphere |
| 10 | infinity | 1.31 | air |  |
| 11 | 8.287 | 2.981 | 1.534 / 55.9 | element 5, asphere |
| 12 | -2.805 | 0.158 | air | asphere |
| 13 | -2.046 | 0.934 | 1.639 / 23.5 | element 6, asphere |
| 14 | -6.137 | 2 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 1.709 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.2814 | 2.3404E-03 | -2.3488E-05 | 0 | 0 |
| 4 | -3.6682 | 2.6665E-03 | 1.1512E-04 | 0 | 0 |
| 8 | -14.601 | 3.6988E-04 | -9.7125E-05 | 5.6438E-06 | 0 |
| 9 | 99 | -7.9415E-04 | -1.4099E-04 | 8.8427E-06 | 0 |
| 11 | 4.7207 | -1.1079E-03 | -2.3551E-04 | -9.0115E-06 | -1.2804E-06 |
| 12 | -5.3835 | -9.1334E-03 | 1.1873E-03 | -9.0401E-05 | 2.4771E-06 |
| 13 | -3.6565 | -1.4292E-03 | 4.4368E-04 | -2.5842E-05 | 1.0241E-06 |
| 14 | -23.028 | 7.3098E-03 | -4.1059E-04 | 1.3435E-05 | -1.7747E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.024 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.01 | mm | 0.12 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.73 | mm | 0.0778 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.64 | mm | 0.0611 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 22.05 | mm | 0.176 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.33 | mm | 0.0346 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.27 | mm | 0.0422 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
