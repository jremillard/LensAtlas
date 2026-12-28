# Wide-angle lens, 7 elements, 2.449 mm, f/1.66

- lens: US12210216B2/embodiment-2
- source: US12210216B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.449
- f_number: 1.66
- half_field_deg: 76.38
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 2.449 mm at
f/1.66, with a half field of 76.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5000 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.3829 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.27004991 | 1.425 | 1.834 / 37.21 | element 1 |
| 2 | 3.651789426 | 2.665 | air |  |
| 3 | 9.265888023 | 0.7 | 1.589 / 61.25 | element 2 |
| 4 | 3.1 | 1.967 | air |  |
| 5 | 7.614045489 | 2.551 | 1.946 / 17.94 | element 3 |
| 6 | 5.785720367 | 0.361 | air |  |
| 7 | infinity | 0.26 | air | stop |
| 8 | 12.37738607 | 3.326 | 1.835 / 42.73 | element 4 |
| 9 | -7.268756022 | 0.682 | air |  |
| 10 | 19.95169905 | 2.402 | 1.593 / 68.34 | element 5 |
| 11 | -8.752645386 | 0.05 | air |  |
| 12 | 10.11520746 | 3.275 | 1.593 / 68.34 | element 6 |
| 13 | -4.611091408 | 0.001 | air |  |
| 14 | -4.611091408 | 0.75 | 1.946 / 17.94 | element 7 |
| 15 | -20.53064994 | 0.338 | air |  |
| 16 | infinity | 0.55 | 1.516 / 64.16 |  |
| 17 | infinity | 2.698 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.449 | mm | 0.0098 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.047 | mm | 0.0564 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.231 | mm | 0.0658 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -79.216 | mm | 0.634 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.919 | mm | 0.0474 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.565 | mm | 0.0845 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.81 | mm | 0.0465 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.371 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 76.3829 deg | 3.91 | mm | 0.0782 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element7` (calculated -6.43348): element focal lengths are computed at the
  555 nm reference wavelength, not with the listed d-line index 1.946/17.94.
- **Doubtful value** `ih` (calculated 3.27824): the printed height may be that of the image sensor,
  or a rounded field angle.
