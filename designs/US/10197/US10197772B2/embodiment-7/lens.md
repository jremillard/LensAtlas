# Camera lens, 5 elements, 6 mm, f/1.65

- lens: US10197772B2/embodiment-7
- source: US10197772B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.65
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens system,
image capturing unit and electronic device". It has 5 elements and 6 aspheric surfaces. The focal
length is 6 mm at f/1.65, with a half field of 28.9 degrees.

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
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.966 | 1 | 1.603 / 60.7 | element 1 |
| 2 | 4.425 | 3.269 | air |  |
| 3 | -2.23 | 1.021 | 1.639 / 23.5 | element 2, asphere |
| 4 | -3.724 | 0.08 | air | asphere |
| 5 | 9.703 | 2.928 | 1.809 / 45.6 | element 3 |
| 6 | -14.482 | -0.164 | air |  |
| 7 | infinity | 2.983 | air | stop |
| 8 | 5.239 | 3.416 | 1.534 / 55.9 | element 4, asphere |
| 9 | -3.153 | 0.145 | air | asphere |
| 10 | -2.487 | 1.152 | 1.639 / 23.5 | element 5, asphere |
| 11 | -10.037 | 2 | air | asphere |
| 12 | infinity | 0.55 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 1.928 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.77524 | 8.7774E-03 | 0 | 0 | 0 |
| 4 | -0.98799 | 5.2125E-03 | 0 | 0 | 0 |
| 8 | -0.44722 | 1.3335E-04 | -6.9815E-05 | 7.7936E-06 | -9.8476E-07 |
| 9 | -2.8594 | 3.2112E-03 | -3.5269E-04 | 1.2013E-05 | 0 |
| 10 | -3.0839 | 4.8022E-03 | -5.2529E-04 | 2.8477E-05 | 0 |
| 11 | -49.262 | 5.9725E-03 | -2.484E-04 | 9.3492E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.8 | mm | 0.126 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.86 | mm | 0.0949 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.59 | mm | 0.0607 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.3 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.51 | mm | 0.0441 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
