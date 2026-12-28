# Wide-angle lens, 6 elements, 3.48 mm, f/2

- lens: US8711492B2/embodiment-1
- source: US8711492B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: 2
- half_field_deg: 77.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Monofocal photographing lens
assembly". It has 6 elements with spherical surfaces only. The focal length is 3.48 mm at f/2, with
a half field of 77.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.582 | 1.1 | 1.697 / 55.5 | element 1 |
| 2 | 2.518 | 1.205 | air |  |
| 3 | 7.994 | 2.939 | 1.847 / 23.8 | element 2 |
| 4 | 9.529 | 0.265 | air |  |
| 5 | infinity | 0.059 | air | stop |
| 6 | -308.743 | 2.73 | 1.516 / 64.1 | element 3 |
| 7 | -4.399 | 0.1 | air |  |
| 8 | 28.521 | 1.998 | 1.729 / 54.7 | element 4 |
| 9 | -9.833 | 0.07 | air |  |
| 10 | 25.376 | 0.6 | 1.847 / 23.8 | element 5 |
| 11 | 5.638 | 0.01 | air |  |
| 12 | 5.638 | 3.225 | 1.729 / 54.7 | element 6 |
| 13 | -15.157 | 1 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.2 |  |
| 17 | infinity | 3.34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.71 | mm | 0.0297 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 31.21 | mm | 0.25 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.62 | mm | 0.069 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.25 | mm | 0.082 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.68 | mm | 0.0694 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.03 | mm | 0.0482 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
