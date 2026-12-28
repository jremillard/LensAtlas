# Wide-angle lens, 6 elements, 3.49 mm, f/2

- lens: US8711492B2/embodiment-3
- source: US8711492B2
- example: Embodiment 3, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.49
- f_number: 2
- half_field_deg: 77.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Monofocal photographing lens
assembly". It has 6 elements with spherical surfaces only. The focal length is 3.49 mm at f/2, with
a half field of 77.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.058 | 1.1 | 1.713 / 53.9 | element 1 |
| 2 | 2.51 | 1.19 | air |  |
| 3 | 7.438 | 2.95 | 1.847 / 23.8 | element 2 |
| 4 | 8.943 | 0.28 | air |  |
| 5 | infinity | 0.075 | air | stop |
| 6 | -98.921 | 2.51 | 1.516 / 64.1 | element 3 |
| 7 | -4.146 | 0.17 | air |  |
| 8 | 22.698 | 1.98 | 1.729 / 54.7 | element 4 |
| 9 | -10.791 | 0.07 | air |  |
| 10 | 33.71 | 0.6 | 1.847 / 23.8 | element 5 |
| 11 | 5.641 | 0.01 | air |  |
| 12 | 5.644 | 3.38 | 1.729 / 54.7 | element 6 |
| 13 | -12.501 | 1.2 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.2 |  |
| 17 | infinity | 3.129 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.49 | mm | 0.014 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 27.5 | mm | 0.22 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.31 | mm | 0.0665 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.29 | mm | 0.0823 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.08 | mm | 0.0646 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.79 | mm | 0.0463 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
