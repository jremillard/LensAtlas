# Wide-angle lens, 7 elements, 3.557 mm, f/1.2

- lens: US9857565B2/embodiment-2
- source: US9857565B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.557
- f_number: 1.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 2 aspheric surfaces. The focal length is 3.557 mm at f/1.2,
with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.50032343 | 8.661 | 1.723 / 37.99 | element 1 |
| 2 | 12.27756724 | 8.207 | air |  |
| 3 | -51.82961497 | 2.438 | 1.569 / 56.04 | element 2 |
| 4 | 11.08797438 | 3.599 | air |  |
| 5 | 161.8571127 | 25.094 | 2.003 / 19.32 | element 3 |
| 6 | -36.76362886 | 6.519 | air |  |
| 7 | infinity | 0.557 | air | stop |
| 8 | 15.45284614 | 8.394 | 1.497 / 81.61 | element 4 |
| 9 | -11.37269533 | 0.103 | air |  |
| 10 | -11.28335292 | 0.754 | 2.003 / 19.32 | element 5 |
| 11 | -24.3333425 | 0.05 | air |  |
| 12 | 12.22948801 | 5.184 | 1.517 / 64.2 | element 6 |
| 13 | -53.85479992 | 4.039 | air |  |
| 14 | 10.24248028 | 3.469 | 1.65 / 21.4 | element 7, asphere |
| 15 | 9.905446436 | 1.5 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -3.009192 | 7.858441E-06 | -4.708879E-06 | -4.08152E-07 | 2.757821E-09 |
| 15 | -4.959133 | 7.579078E-04 | -6.727558E-06 | -9.329642E-07 | 1.6774E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5566 | mm | 0.0142 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.813 | mm | 0.167 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.783 | mm | 0.126 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 31.612884 | mm | 0.253 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.679 | mm | 0.117 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -21.412 | mm | 0.171 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.759 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 149.348036 | mm | 1.19 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 31.8866), `f_element5` (calculated -21.6013),
  `f_element7` (calculated 151.608): printed focal length is at the 555 nm reference wavelength, the
  indices are d-line values.
