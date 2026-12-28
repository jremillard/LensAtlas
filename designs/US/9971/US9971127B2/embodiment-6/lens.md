# Wide-angle lens, 7 elements, 3.714 mm, f/1.4

- lens: US9971127B2/embodiment-6
- source: US9971127B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.714
- f_number: 1.4
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 4 aspheric surfaces. The focal length is 3.714 mm at f/1.4,
with a half field of 89.95 degrees.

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
- Half field: 89.947 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.395572 | 2.502 | 1.517 / 64.2 | element 1 |
| 2 | 9.895564402 | 6.448 | air |  |
| 3 | -50.53624354 | 2.081 | 1.517 / 64.2 | element 2 |
| 4 | 6.573286609 | 8.42 | air |  |
| 5 | 24.92472538 | 12.864 | 1.565 / 58 | element 3, asphere |
| 6 | -8.687444677 | -1.233 | air | asphere |
| 7 | infinity | 1.283 | air | stop |
| 8 | 9.646159075 | 6.395 | 1.517 / 64.2 | element 4 |
| 9 | -12.12977359 | 0.05 | air |  |
| 10 | -42.02401278 | 1.473 | 1.65 / 21.4 | element 5, asphere |
| 11 | 5.111986966 | 1.465 | air | asphere |
| 12 | 11.31865697 | 1.738 | 1.497 / 81.61 | element 6 |
| 13 | -152.6762488 | 1.74 | air |  |
| 14 | 8.904426344 | 2.955 | 1.497 / 81.61 | element 7 |
| 15 | 69.07278594 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -27.89256 | 1.49998E-04 | -2.861642E-06 | 5.906651E-08 | 3.47131E-10 |
| 6 | -4.698811 | -5.092334E-04 | 1.354344E-05 | -2.914722E-07 | 3.827772E-09 |
| 10 | 50 | -5.624739E-04 | 5.108089E-06 | 7.292896E-09 | -5.448557E-10 |
| 11 | -2.719616 | 9.508751E-04 | -3.254204E-05 | 1.433719E-06 | -2.493233E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7144 | mm | 0.0149 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.690518 | mm | 0.19 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.08541 | mm | 0.0887 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.192558 | mm | 0.106 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.522512 | mm | 0.0922 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.868451 | mm | 0.0549 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.229661 | mm | 0.17 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 20.192241 | mm | 0.162 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -6.9264): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 0.9% difference for
  high-dispersion glass).
