# Wide-angle lens, 6 elements, 3.22 mm, f/2.8

- lens: US10203484B2/embodiment-2
- source: US10203484B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 2.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements with spherical surfaces only. The focal length is 3.22 mm at
f/2.8, with a half field of 70 degrees.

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
| 1 | 15.50383959 | 1.333 | 1.806 / 40.73 | element 1 |
| 2 | 2.760266226 | 2.118 | air |  |
| 3 | 952.4680298 | 1.654 | 2.002 / 19.32 | element 2 |
| 4 | -10.33767361 | 0.348 | air |  |
| 5 | -5.848965726 | 4.36 | 1.806 / 40.73 | element 3 |
| 6 | -5.720412939 | 0.2 | air |  |
| 7 | infinity | 1.178 | air | stop |
| 8 | 22.21817872 | 2.783 | 1.593 / 68.62 | element 4 |
| 9 | -3.127070653 | 0.01 | air |  |
| 10 | -3.127070653 | 1.158 | 2.002 / 19.32 | element 5 |
| 11 | -5.833948357 | 1.178 | air |  |
| 12 | 150.2215993 | 1.504 | 1.593 / 68.62 | element 6 |
| 13 | -11.09936717 | 2.15 | air |  |
| 14 | infinity | 1 | 1.517 / 64.13 |  |
| 15 | infinity | 3.005 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.351 | mm | 0.0348 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.125 | mm | 0.081 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.874 | mm | 0.159 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.809 | mm | 0.0385 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.493 | mm | 0.0679 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 17.449 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 10.215): printed 10.125 is the focal length at the 555
  nm reference wavelength; the table's d-line index gives 10.215.
