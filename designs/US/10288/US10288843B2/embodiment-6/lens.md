# Wide-angle lens, 5 elements, 2.026 mm, f/1.8

- lens: US10288843B2/embodiment-6
- source: US10288843B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.026
- f_number: 1.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 5 elements and 4 aspheric surfaces. The focal length is 2.026 mm at f/1.8,
with a half field of 90 degrees.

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
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.87427849 | 1.086 | 2.001 / 29.13 | element 1 |
| 2 | 9.692257937 | 4.477 | air |  |
| 3 | -102.993592 | 2.372 | 1.565 / 58 | element 2, asphere |
| 4 | 3.15264267 | 3.332 | air | asphere |
| 5 | 11.85209804 | 22.998 | 1.946 / 17.98 | element 3 |
| 6 | 19.69744595 | 0.542 | air |  |
| 7 | infinity | -0.485 | air | stop |
| 8 | 6.262738052 | 2.241 | 1.497 / 81.61 | element 4 |
| 9 | -10.38055983 | 0.05 | air |  |
| 10 | 12.25743473 | 13.536 | 1.565 / 58 | element 5, asphere |
| 11 | -4.068268967 | 1 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 0.022 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 43.76999 | -5.54282E-07 | -2.168209E-06 | 2.535225E-08 | -1.619395E-10 |
| 4 | -0.7946481 | -1.392661E-03 | -6.211069E-06 | -4.638327E-08 | -7.492735E-09 |
| 10 | -37.25463 | 1.48961E-03 | -2.885717E-04 | 2.110022E-05 | -9.821818E-07 |
| 11 | -6.872322 | 3.022977E-03 | -5.110123E-05 | 2.811328E-06 | -5.879899E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.026 | mm | 0.0081 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.791 | mm | 0.11 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.354 | mm | 0.0428 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.807 | mm | 0.102 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.209 | mm | 0.0657 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.698 | mm | 0.0616 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 12.9713): patent's reference wavelength is 555 nm, the
  table's indices are d-line; about 1% for this high-dispersion element.
