# Wide-angle lens, 5 elements, 2.804 mm, f/2.4

- lens: US10288843B2/embodiment-4
- source: US10288843B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.804
- f_number: 2.4
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 5 elements and 4 aspheric surfaces. The focal length is 2.804 mm at f/2.4,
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
| 1 | 34.6619718 | 5.124 | 2.001 / 29.13 | element 1 |
| 2 | 9.733754398 | 4.21 | air |  |
| 3 | -105.7888316 | 1.478 | 1.618 / 49.82 | element 2 |
| 4 | 6.847276186 | 2.421 | air |  |
| 5 | 38.05852173 | 24.196 | 1.661 / 20.4 | element 3, asphere |
| 6 | -22.1083894 | 0.346 | air | asphere |
| 7 | infinity | -0.296 | air | stop |
| 8 | 4.344989043 | 4.4 | 1.497 / 81.61 | element 4 |
| 9 | -7.012046028 | 0.05 | air |  |
| 10 | -14.29228301 | 0.3 | 1.661 / 20.4 | element 5, asphere |
| 11 | 12.81036036 | 1 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 5.921 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -15.79518 | -2.183175E-05 | -1.78343E-07 | -6.399949E-09 | 5.123026E-10 |
| 6 | -14.94154 | -1.844424E-05 | 8.505837E-06 | 4.182709E-06 | 1.065652E-07 |
| 10 | 20.28769 | -3.421904E-03 | 4.384853E-04 | -4.955045E-05 | 2.587485E-06 |
| 11 | -44.91375 | 1.618531E-03 | 2.530162E-04 | -1.699876E-05 | 2.289773E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.804 | mm | 0.0112 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.983 | mm | 0.12 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.321 | mm | 0.0826 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.994 | mm | 0.2 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.182 | mm | 0.0495 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.086 | mm | 0.0807 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -10.1752): patent's reference wavelength is 555 nm,
  the table's indices are d-line; about 1% for this high-dispersion element.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
