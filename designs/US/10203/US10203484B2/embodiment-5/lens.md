# Wide-angle lens, 6 elements, 3.127 mm, f/1.8

- lens: US10203484B2/embodiment-5
- source: US10203484B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.127
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.127 mm at
f/1.8, with a half field of 70 degrees.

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
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.52959102 | 5 | 1.642 / 47.71 | element 1, asphere |
| 2 | 3.656930247 | 3.206 | air | asphere |
| 3 | -19.03679349 | 4.722 | 2.002 / 21.75 | element 2, asphere |
| 4 | -8.777441966 | 0.491 | air | asphere |
| 5 | -6.302756358 | 5 | 1.599 / 63.03 | element 3, asphere |
| 6 | -6.357767215 | 0.573 | air | asphere |
| 7 | infinity | 0.11 | air | stop |
| 8 | 6.553909147 | 2.213 | 1.609 / 61.98 | element 4, asphere |
| 9 | -8.370818948 | 0.05 | air | asphere |
| 10 | -309.8312771 | 1.494 | 2.003 / 19.32 | element 5, asphere |
| 11 | 5.79800065 | 0.361 | air | asphere |
| 12 | 5.438259454 | 5 | 1.626 / 58.42 | element 6, asphere |
| 13 | 82.45234349 | 0.409 | air | asphere |
| 14 | infinity | 1 | 1.517 / 64.13 |  |
| 15 | infinity | 1.213 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -9.044622E-06 | 0 |
| 2 | 0 | 3.330375E-04 | 0 |
| 3 | 0.05145221 | 8.977547E-05 | 0 |
| 4 | 0.00222199 | 8.316463E-04 | 0 |
| 5 | 0.005078937 | 8.913196E-04 | 0 |
| 6 | -0.06610452 | 8.067903E-04 | 0 |
| 8 | -0.09215798 | 2.833138E-04 | 0 |
| 9 | -0.0001091084 | 9.664308E-04 | 0 |
| 10 | -71.19537 | -1.096479E-04 | 0 |
| 11 | -0.01898911 | 9.0537E-06 | 0 |
| 12 | -0.08950428 | 4.303931E-04 | -5.396444E-05 |
| 13 | 1.814825 | 9.087982E-04 | 1.430575E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.127 | mm | 0.0125 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.638 | mm | 0.0531 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.091 | mm | 0.105 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 36.67 | mm | 0.293 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.375 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.611 | mm | 0.0449 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.049 | mm | 0.0724 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 13.2112): printed 13.091 is at the 555 nm reference
  wavelength; d-line index gives 13.211.
- **Doubtful value** `f_element5` (calculated -5.66105): printed -5.611 is at 555 nm; d-line gives
  -5.661.
