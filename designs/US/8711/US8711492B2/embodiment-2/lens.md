# Wide-angle lens, 6 elements, 3.56 mm, f/2

- lens: US8711492B2/embodiment-2
- source: US8711492B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2
- half_field_deg: 77.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Monofocal photographing lens
assembly". It has 6 elements with spherical surfaces only. The focal length is 3.56 mm at f/2, with
a half field of 77.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -140.265 | 1.29 | 1.603 / 60.6 | element 1 |
| 2 | 2.531 | 1.1 | air |  |
| 3 | 8.194 | 3.05 | 1.847 / 23.8 | element 2 |
| 4 | 9.383 | 0.27 | air |  |
| 5 | infinity | 0.053 | air | stop |
| 6 | infinity | 2.94 | 1.729 / 54.7 | element 3 |
| 7 | -4.788 | 0.77 | air |  |
| 8 | 18.419 | 1.95 | 1.729 / 54.7 | element 4 |
| 9 | -13.421 | 0.1 | air |  |
| 10 | 41.196 | 0.6 | 1.847 / 23.8 | element 5 |
| 11 | 5.711 | 0.01 | air |  |
| 12 | 5.714 | 3.13 | 1.729 / 54.7 | element 6 |
| 13 | -16.692 | 0.5 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.2 |  |
| 17 | infinity | 2.816 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.11 | mm | 0.0329 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 35.09 | mm | 0.281 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.57 | mm | 0.0526 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.93 | mm | 0.0874 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.89 | mm | 0.0631 | printed | TABLE-US-00002 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
