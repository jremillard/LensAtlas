# Wide-angle lens, 7 elements, 2.384 mm, f/1.6

- lens: US12210216B2/embodiment-6
- source: US12210216B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.384
- f_number: 1.6
- half_field_deg: 77.62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 2.384 mm at
f/1.6, with a half field of 77.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5000 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.6167 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.55422941 | 1.172 | 1.834 / 37.21 | element 1 |
| 2 | 3.360056171 | 3.082 | air |  |
| 3 | 8.705154833 | 0.7 | 1.589 / 61.25 | element 2 |
| 4 | 3.059597338 | 0.734 | air |  |
| 5 | 9.458202749 | 2.937 | 1.946 / 17.94 | element 3 |
| 6 | 7.062189369 | 0.191 | air |  |
| 7 | infinity | 0.316 | air | stop |
| 8 | 23.81266487 | 4.5 | 1.835 / 42.73 | element 4 |
| 9 | -6.098752929 | 0.05 | air |  |
| 10 | 10.5464003 | 3.507 | 1.593 / 68.34 | element 5 |
| 11 | -9.222668627 | 0.05 | air |  |
| 12 | 11.0918242 | 2.678 | 1.593 / 68.34 | element 6 |
| 13 | -4.9903299 | 0.001 | air |  |
| 14 | -4.9903299 | 0.765 | 1.946 / 17.94 | element 7 |
| 15 | -41.58427497 | 0.117 | air |  |
| 16 | infinity | 0.55 | 1.516 / 64.16 |  |
| 17 | infinity | 2.65 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3836 | mm | 0.00953 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.36 | mm | 0.0589 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.37 | mm | 0.067 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -72.751 | mm | 0.582 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.218 | mm | 0.0497 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.864 | mm | 0.0709 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.174 | mm | 0.0494 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.997 | mm | 0.048 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 77.6167 deg | 3.91 | mm | 0.0782 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element7` (calculated -6.05612): element focal lengths are computed at the
  555 nm reference wavelength, not with the listed d-line index 1.946/17.94.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
