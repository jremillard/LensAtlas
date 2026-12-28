# Telephoto lens, 13 elements, 391.997 mm, f/4.06

- lens: US9042038B2/embodiment-2
- source: US9042038B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.997
- f_number: 4.06
- half_field_deg: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system and
electronic apparatus having the same". It has 13 elements with spherical surfaces only. The focal
length is 391.997 mm at f/4.06, with a half field of 1.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.5815 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 448.071 | 10 | 1.48749 / 70.44 | element 1 |
| 2 | -448.071 | 0.1 | air |  |
| 3 | 101.447 | 19.3 | 1.497 / 81.61 | element 2 |
| 4 | -292.79 | 0.143 | air |  |
| 5 | -320.628 | 5.3 | 1.7725 / 49.62 | element 3 |
| 6 | 541.76 | 49.323 | air |  |
| 7 | 92.091 | 2.5 | 1.6968 / 55.46 | element 4 |
| 8 | 45.748 | 17.3 | 1.497 / 81.61 | element 5 |
| 9 | 529.597 | 4.502738 | air |  |
| 10 | 443.518 | 4.53 | 1.84666 / 23.78 | element 6 |
| 11 | -152.131 | 1.5 | 1.83481 / 42.72 | element 7 |
| 12 | 85.162 | 39.626478 | air |  |
| 13 | infinity | 3.85 | air | stop |
| 14 | 34.823 | 8 | 1.56883 / 56.04 | element 8 |
| 15 | 448.071 | 2 | 1.84666 / 23.78 | element 9 |
| 16 | 35.837 | 4.24 | air |  |
| 17 | 138.726 | 5.3 | 1.5168 / 64.2 | element 10 |
| 18 | -138.726 | 3.018 | air |  |
| 19 | -126.198 | 3.81 | 1.84666 / 23.78 | element 11 |
| 20 | -32.485 | 1 | 1.7495 / 35.04 | element 12 |
| 21 | 59.13 | 20.759 | air |  |
| 22 | 87.561 | 6 | 1.84666 / 23.78 | element 13 |
| 23 | -1000 | 92.697846 | air |  |
| 24 | infinity | 4 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.99578 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.997165 | mm | 1.57 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
