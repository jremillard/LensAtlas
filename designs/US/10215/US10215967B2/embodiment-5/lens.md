# Wide-angle lens, 5 elements, 4.787 mm, f/2.4

- lens: US10215967B2/embodiment-5
- source: US10215967B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.787
- f_number: 2.4
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements with spherical surfaces only. The focal length is 4.787 mm at
f/2.4, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0042 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.12160025 | 5.234 | 2.001 / 29.13 | element 1 |
| 2 | 5.016962923 | 14.853 | air |  |
| 3 | infinity | 0.2 | air | stop |
| 4 | 251.2507512 | 4.544 | 1.834 / 37.29 | element 2 |
| 5 | -11.93321553 | 0.2 | air |  |
| 6 | 10.37058103 | 4.914 | 1.497 / 81.56 | element 3 |
| 7 | -11.47659126 | 0.364 | air |  |
| 8 | -9.668074693 | 3 | 2.002 / 19.32 | element 4 |
| 9 | 174.4276302 | 0.2 | air |  |
| 10 | 14.82576129 | 5.084 | 1.497 / 81.56 | element 5 |
| 11 | -15.64687455 | 4.407 | air |  |
| 12 | infinity | 1 | 1.517 / 64.13 |  |
| 13 | infinity | 1.005 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7871 | mm | 0.0191 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.2981 | mm | 0.0664 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.6948 | mm | 0.11 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.8184 | mm | 0.0945 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.98734 | mm | 0.0719 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.177 | mm | 0.129 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -9.0681): printed -8.98734 is at the 555 nm reference
  wavelength; the d-line index gives -9.068.
