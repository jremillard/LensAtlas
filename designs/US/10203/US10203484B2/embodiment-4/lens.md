# Wide-angle lens, 6 elements, 3.424 mm, f/1.8

- lens: US10203484B2/embodiment-4
- source: US10203484B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.424
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements with spherical surfaces only. The focal length is 3.424 mm at
f/1.8, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.44749113 | 3.743 | 1.646 / 53.81 | element 1 |
| 2 | 3.467764375 | 3.045 | air |  |
| 3 | -85.77732511 | 3.507 | 2.003 / 19.32 | element 2 |
| 4 | -16.08019123 | 0.559 | air |  |
| 5 | -6.023474643 | 5 | 1.622 / 59.37 | element 3 |
| 6 | -6.662393423 | 0.05 | air |  |
| 7 | infinity | 0.514 | air | stop |
| 8 | 10.55942956 | 5 | 1.593 / 68.62 | element 4 |
| 9 | -4.890551494 | 0.116 | air |  |
| 10 | -4.752212769 | 1 | 2.003 / 19.32 | element 5 |
| 11 | -10.79771251 | 0.05 | air |  |
| 12 | 11.79403333 | 3.533 | 1.593 / 68.62 | element 6 |
| 13 | -20.73414644 | 0.409 | air |  |
| 14 | infinity | 1 | 1.517 / 64.13 |  |
| 15 | infinity | 4.147 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.424 | mm | 0.0137 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.471 | mm | 0.0518 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 19.073 | mm | 0.153 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 50.168 | mm | 0.401 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.395 | mm | 0.0512 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.148 | mm | 0.0732 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.181 | mm | 0.105 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 19.246): printed 19.073 is at the 555 nm reference
  wavelength; d-line index gives 19.246.
- **Doubtful value** `f_element5` (calculated -9.22666): printed -9.148 is at 555 nm; d-line gives
  -9.227.
