# Wide-angle lens, 6 elements, 2.124 mm, f/2.2

- lens: US10203484B2/embodiment-6
- source: US10203484B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.124
- f_number: 2.2
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements with spherical surfaces only. The focal length is 2.124 mm at
f/2.2, with a half field of 110 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.10767651 | 5 | 2.001 / 29.13 | element 1 |
| 2 | 6.132862678 | 5.989 | air |  |
| 3 | 815.0717393 | 1 | 1.599 / 66.37 | element 2 |
| 4 | 4.444833556 | 5.803 | air |  |
| 5 | 13.03307924 | 5 | 1.849 / 34.26 | element 3 |
| 6 | -18.90345949 | 2.151 | air |  |
| 7 | infinity | 2.115 | air | stop |
| 8 | 13.09930283 | 1.689 | 1.593 / 68.62 | element 4 |
| 9 | -4.530224397 | 0.173 | air |  |
| 10 | -4.20527175 | 1 | 2.003 / 19.32 | element 5 |
| 11 | -12.07694553 | 0.05 | air |  |
| 12 | 10.89874425 | 1.698 | 1.593 / 68.62 | element 6 |
| 13 | -12.47490715 | 0.169 | air |  |
| 14 | infinity | 1 | 1.517 / 64.13 |  |
| 15 | infinity | 5.027 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.124 | mm | 0.0085 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.285 | mm | 0.0743 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.445 | mm | 0.0596 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.74 | mm | 0.0779 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.873 | mm | 0.047 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.811 | mm | 0.0545 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.058 | mm | 0.0805 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -6.86955): printed -6.811 is at the 555 nm reference
  wavelength; d-line index gives -6.870.
