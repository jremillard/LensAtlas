# Wide-angle lens, 5 elements, 2.712 mm, f/2.2

- lens: US9823450B2/embodiment-4
- source: US9823450B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.712
- f_number: 2.2
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 6 aspheric surfaces. The focal length is 2.712 mm at f/2.2,
with a half field of 55 degrees.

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
- Half field: 55.0004 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.16194394 | 3.033 | 1.591 / 66.52 | element 1 |
| 2 | 2.204042949 | 4.149 | air |  |
| 3 | 5.812726679 | 0.72 | 1.675 / 55.68 | element 2 |
| 4 | -5.012562823 | 0 | air |  |
| 5 | infinity | 1.79 | air | stop |
| 6 | -6.134754874 | 0.498 | 1.65 / 21.4 | element 3, asphere |
| 7 | 3.980260475 | 0.05 | air | asphere |
| 8 | 4.570306869 | 2.681 | 1.563 / 57.96 | element 4, asphere |
| 9 | -2.447956936 | 0.05 | air | asphere |
| 10 | 11.93697901 | 1.594 | 1.565 / 58 | element 5, asphere |
| 11 | 16.43435637 | 0.5 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.13 |  |
| 13 | infinity | 1.393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 2.177089 | -3.468464E-02 | -6.596292E-04 | 7.62449E-04 | -1.914691E-04 |
| 7 | 0.2273836 | -2.990485E-02 | 4.182255E-03 | -5.063976E-04 | 1.653376E-05 |
| 8 | 1.039037 | -1.195717E-02 | 1.279357E-03 | -8.69018E-05 | 3.042786E-06 |
| 9 | -1.002461 | -4.888592E-04 | 7.284707E-06 | -2.305995E-05 | 1.746632E-05 |
| 10 | 13.61607 | 2.31297E-04 | -8.562662E-06 | -6.952614E-06 | -9.701009E-07 |
| 11 | 29.78866 | -6.228958E-05 | 4.067472E-05 | 1.259237E-05 | 1.30601E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.712 | mm | 0.0108 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.682 | mm | 0.0375 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.087 | mm | 0.0327 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.613 | mm | 0.0289 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.274 | mm | 0.0262 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 68.216 | mm | 0.546 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -3.64323): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
