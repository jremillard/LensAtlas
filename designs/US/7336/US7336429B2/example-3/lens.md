# Camera lens, 16 elements, 56.1 mm, f/4.4

- lens: US7336429B2/example-3
- source: US7336429B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.1
- f_number: 4.4
- half_field_deg: 15.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 56.1 mm at f/4.4, with a half field of 15.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.9323 | 2 | 1.84666 | element 1 |
| 2 | 52.161 | 5.6701 | 1.49782 | element 2 |
| 3 | -1044.7209 | 10.3 | air |  |
| 4 | 66.1595 | 5.1272 | 1.48749 | element 3 |
| 5 | -753.2747 | 2 | air |  |
| 6 | 1816.6242 | 3.2694 | 1.84666 | element 4 |
| 7 | -22.9286 | 1.2 | 1.772499 | element 5 |
| 8 | 31.7893 | 3.1628 | air |  |
| 9 | -23.288 | 1.2 | 1.772499 | element 6 |
| 10 | -206.7476 | 18.93291 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | -587.4114 | 3.2398 | 1.595509 | element 7 |
| 13 | -55.1914 | 0.2 | air |  |
| 14 | 51.7471 | 5.1836 | 1.49782 | element 8 |
| 15 | -23.3978 | 1.2 | 1.84666 | element 9 |
| 16 | -45.6612 | 0.2 | air |  |
| 17 | 21.2218 | 3.2429 | 1.595509 | element 10 |
| 18 | 46.1602 | 4.2112 | air |  |
| 19 | 132.9859 | 1.1 | 1.84666 | element 11 |
| 20 | 38.8287 | 3.324 | 1.48749 | element 12 |
| 21 | -63.9525 | 3 | air |  |
| 22 | 144.7819 | 2.7288 | 1.805181 | element 13 |
| 23 | -30.6709 | 1.1 | 1.804398 | element 14 |
| 24 | 29.8104 | 7.6837 | air |  |
| 25 | 35.9832 | 2.8689 | 1.595509 | element 15 |
| 26 | -138.6427 | 2.4904 | air |  |
| 27 | -16.0977 | 1.1 | 1.772499 | element 16 |
| 28 | -28.2521 | 42.852363 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.1 | mm | 0.224 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
