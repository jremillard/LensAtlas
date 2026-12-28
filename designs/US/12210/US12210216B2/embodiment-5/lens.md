# Wide-angle lens, 7 elements, 2.422 mm, f/1.64

- lens: US12210216B2/embodiment-5
- source: US12210216B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.422
- f_number: 1.64
- half_field_deg: 76.57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 2.422 mm at
f/1.64, with a half field of 76.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5000 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.5671 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.635450401 | 1.278 | 1.834 / 37.21 | element 1 |
| 2 | 3.400345576 | 3.174 | air |  |
| 3 | 8.915283076 | 0.7 | 1.589 / 61.25 | element 2 |
| 4 | 3.062358198 | 0.967 | air |  |
| 5 | 8.727403909 | 2.593 | 1.946 / 17.94 | element 3 |
| 6 | 6.846858771 | 0.203 | air |  |
| 7 | infinity | 0.422 | air | stop |
| 8 | 23.14202167 | 4.259 | 1.835 / 42.73 | element 4 |
| 9 | -6.14605637 | 0.083 | air |  |
| 10 | 11.48587519 | 3.688 | 1.593 / 68.34 | element 5 |
| 11 | -9.145630573 | 0.05 | air |  |
| 12 | 11.22005016 | 2.178 | 1.593 / 68.34 | element 6 |
| 13 | -5.213096458 | 0.001 | air |  |
| 14 | -5.213096458 | 0.7 | 1.946 / 17.94 | element 7 |
| 15 | -36.24168963 | 0.397 | air |  |
| 16 | infinity | 0.55 | 1.516 / 64.16 |  |
| 17 | infinity | 2.758 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4216 | mm | 0.00969 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.531 | mm | 0.0602 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.261 | mm | 0.0661 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -101.927 | mm | 0.815 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.204 | mm | 0.0496 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.178 | mm | 0.0734 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.445 | mm | 0.0516 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 76.5671 deg | 3.91 | mm | 0.0782 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element7` (calculated -6.50789): element focal lengths are computed at the
  555 nm reference wavelength, not with the listed d-line index 1.946/17.94.
- **Doubtful value** `ih` (calculated 3.27617): the printed height may be that of the image sensor,
  or a rounded field angle.
