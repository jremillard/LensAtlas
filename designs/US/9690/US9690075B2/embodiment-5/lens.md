# Wide-angle lens, 6 elements, 3.834 mm, f/2

- lens: US9690075B2/embodiment-5
- source: US9690075B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.834
- f_number: 2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.834 mm at f/2,
with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.10356 | air | stop |
| 2 | 3.57498 | 0.758312 | 1.565 / 58 | element 1, asphere |
| 3 | -53.4333 | 0.471758 | air | asphere |
| 4 | -2.4984 | 0.230001 | 1.65 / 21.4 | element 2, asphere |
| 5 | -7.84943 | 0.06734 | air | asphere |
| 6 | 4.1449 | 0.523309 | 1.565 / 54 | element 3, asphere |
| 7 | 6.53253 | 0.132353 | air | asphere |
| 8 | 2.50246 | 0.528856 | 1.565 / 58 | element 4, asphere |
| 9 | 6.90473 | 0.670149 | air | asphere |
| 10 | 8.53489 | 0.600003 | 1.607 / 26.6 | element 5, asphere |
| 11 | -1.50648 | 0.353614 | air | asphere |
| 12 | -4.02388 | 0.345731 | 1.632 / 23.4 | element 6, asphere |
| 13 | 1.48248 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.308573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -20.307921 | 4.44977E-02 | -4.06523E-02 | 2.23651E-02 | -1.03457E-02 | 0 | 0 |
| 3 | 49.908153 | -2.58174E-02 | -2.32404E-02 | 5.79528E-03 | -7.19697E-03 | 0 | 0 |
| 4 | -4.229147 | -2.32121E-02 | -4.35672E-02 | -3.43492E-03 | -2.37846E-03 | 0 | 0 |
| 5 | 24.583356 | -4.27728E-03 | -9.33349E-03 | -8.54537E-03 | 3.12035E-03 | 0 | 0 |
| 6 | -25.001967 | -2.25266E-03 | -8.64103E-03 | 2.93351E-03 | -1.93581E-03 | 0 | 0 |
| 7 | -12.821488 | -4.58218E-02 | -7.95743E-03 | 5.21564E-03 | -1.55447E-03 | 0 | 0 |
| 8 | -6.774694 | 3.66103E-03 | -3.04655E-03 | 6.25305E-05 | 2.11192E-05 | 0 | 0 |
| 9 | -49.998611 | -3.75054E-03 | 1.80365E-03 | 1.88218E-04 | -2.07381E-04 | 0 | 0 |
| 10 | -1.786825 | -3.85058E-02 | -6.88251E-03 | 1.53477E-03 | 2.77274E-04 | 1.07215E-05 | -2.87685E-05 |
| 11 | -6.078994 | -1.26197E-02 | 4.01272E-04 | 3.26186E-04 | -7.46187E-06 | -2.08707E-05 | 2.63986E-06 |
| 12 | -42.290606 | -2.98305E-02 | 1.04354E-02 | -3.8797E-03 | -8.64244E-05 | 2.16119E-04 | -2.60452E-05 |
| 13 | -7.2226 | -1.03214E-02 | -7.55628E-04 | 1.12212E-04 | -3.71575E-07 | -9.76374E-07 | 2.29272E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83421 | mm | 0.0153 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.94055 | mm | 0.0475 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.68833 | mm | 0.0455 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.5342 | mm | 0.148 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.63655 | mm | 0.0531 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.14391 | mm | 0.0172 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.66054 | mm | 0.0133 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 45 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `f_element2` (calculated -5.73543): patent's element focal lengths are for its
  555 nm reference wavelength, indices are d-line.
