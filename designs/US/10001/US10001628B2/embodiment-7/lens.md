# Wide-angle lens, 6 elements, 1.998 mm, f/1.4

- lens: US10001628B2/embodiment-7
- source: US10001628B2
- example: Embodiment 7, TABLE-US-00023 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.998
- f_number: 1.4
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 4 aspheric surfaces. The focal length is 1.998 mm at f/1.4,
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
| 1 | 61.62430692 | 3.444 | 1.565 / 58 | element 1, asphere |
| 2 | 5.051306475 | 11.307 | air | asphere |
| 3 | -29.30807508 | 2.332 | 1.497 / 81.61 | element 2 |
| 4 | 9.268775637 | 2.317 | air |  |
| 5 | 16.62741983 | 18.31 | 2.003 / 19.32 | element 3 |
| 6 | 42.53643586 | 0.407 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 15.89888189 | 8.589 | 1.565 / 58 | element 4, asphere |
| 9 | -6.395166287 | 0.063 | air | asphere |
| 10 | 9.367929774 | 3.875 | 1.639 / 44.87 | element 5 |
| 11 | -12.33074651 | 0.081 | air |  |
| 12 | -11.7098406 | 7.95 | 2.003 / 19.32 | element 6 |
| 13 | 328.4082186 | 0.45 | air |  |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.026 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -19.97475 | -2.443943E-06 | 1.317317E-09 | 2.51095E-12 | -1.268783E-15 |
| 2 | -1.066196 | 1.709912E-04 | 1.291454E-07 | -3.628815E-09 | -1.416425E-10 |
| 8 | -46.30995 | 6.564743E-04 | -1.216181E-04 | 6.988306E-06 | -3.062335E-07 |
| 9 | -0.01961243 | 2.520287E-04 | 6.60083E-06 | -3.1218E-07 | 7.20531E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.998 | mm | 0.00799 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.927 | mm | 0.0794 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.858 | mm | 0.111 | printed | TABLE-US-00023 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.901 | mm | 0.159 | printed | TABLE-US-00023 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.35 | mm | 0.0748 | printed | TABLE-US-00023 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.916 | mm | 0.0713 | printed | TABLE-US-00023 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.043 | mm | 0.0883 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  distance to the image, stop.
- **Doubtful values** `f_element3` (calculated 20.1027), `f_element6` (calculated -11.1424): printed
  element focal length is at the 555 nm reference wavelength; the table index (2.003/19.32) is a
  d-line value.
