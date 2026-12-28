# Wide-angle lens, 7 elements, 3.548 mm, f/1.4

- lens: US9971127B2/embodiment-7
- source: US9971127B2
- example: Embodiment 7, TABLE-US-00023 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.548
- f_number: 1.4
- half_field_deg: 89.94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 4 aspheric surfaces. The focal length is 3.548 mm at f/1.4,
with a half field of 89.94 degrees.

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
- Half field: 89.9439 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.17875198 | 2.175 | 1.569 / 56.04 | element 1 |
| 2 | 9.620453189 | 6.061 | air |  |
| 3 | -68.64268359 | 2.043 | 1.497 / 81.61 | element 2 |
| 4 | 6.823660148 | 10.858 | air |  |
| 5 | 16.41979029 | 10.144 | 1.565 / 58 | element 3, asphere |
| 6 | -10.60847856 | -0.602 | air | asphere |
| 7 | infinity | 2.497 | air | stop |
| 8 | 7.763220985 | 4.232 | 1.565 / 58 | element 4, asphere |
| 9 | -11.11542134 | 0.05 | air | asphere |
| 10 | -60.62447362 | 3.077 | 2.003 / 19.32 | element 5 |
| 11 | 6.301812305 | 1.718 | air |  |
| 12 | 9.331032499 | 1.424 | 1.497 / 81.61 | element 6 |
| 13 | 31.76865563 | 1.049 | air |  |
| 14 | 11.13231175 | 0.968 | 2.001 / 29.13 | element 7 |
| 15 | 21.18447334 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.632 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -13.58636 | 2.426764E-04 | -6.480474E-06 | 1.12611E-07 | 2.676202E-11 |
| 6 | -5.641282 | -5.9574E-04 | 1.969887E-05 | -4.37991E-07 | 6.10799E-09 |
| 8 | -0.8337465 | -1.959381E-04 | 7.487283E-06 | -2.410507E-07 | 2.565746E-09 |
| 9 | 1.738905 | 3.500925E-04 | 8.355636E-06 | -2.389796E-07 | 5.462664E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5483 | mm | 0.0142 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.004873 | mm | 0.16 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.349259 | mm | 0.0988 | printed | TABLE-US-00023 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.157055 | mm | 0.105 | printed | TABLE-US-00023 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.776302 | mm | 0.0702 | printed | TABLE-US-00023 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.51332 | mm | 0.0441 | printed | TABLE-US-00023 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 25.975169 | mm | 0.208 | printed | TABLE-US-00023 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 22.219909 | mm | 0.178 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -5.56328): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 0.9% difference for
  high-dispersion glass).
