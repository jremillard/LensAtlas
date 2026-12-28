# Wide-angle lens, 6 elements, 3.133 mm, f/2.2

- lens: US10203484B2/embodiment-3
- source: US10203484B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.133
- f_number: 2.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements with spherical surfaces only. The focal length is 3.133 mm at
f/2.2, with a half field of 70 degrees.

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
| 1 | 21.06858721 | 5 | 1.592 / 67.02 | element 1 |
| 2 | 4.902623177 | 5.083 | air |  |
| 3 | -50.27573594 | 1 | 1.592 / 67.02 | element 2 |
| 4 | 5.28482509 | 6.289 | air |  |
| 5 | 8.156101376 | 1.615 | 1.834 / 37.29 | element 3 |
| 6 | -52.15251242 | 2.843 | air |  |
| 7 | infinity | 1.008 | air | stop |
| 8 | 17.62206835 | 1.669 | 1.623 / 58.12 | element 4 |
| 9 | -3.569767174 | 0.005 | air |  |
| 10 | -3.569767174 | 1 | 2.002 / 19.32 | element 5 |
| 11 | -9.586705053 | 2.701 | air |  |
| 12 | 7.668903113 | 1.633 | 1.589 / 61.25 | element 6 |
| 13 | 64.06146642 | 1.151 | air |  |
| 14 | infinity | 1 | 1.517 / 64.13 |  |
| 15 | infinity | 3.003 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13312 | mm | 0.0125 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.165 | mm | 0.0973 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.002 | mm | 0.064 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.516 | mm | 0.0681 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.898 | mm | 0.0392 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.139 | mm | 0.0491 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.587 | mm | 0.117 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -6.19131): printed -6.139 is at the 555 nm reference
  wavelength; d-line index gives -6.191.
