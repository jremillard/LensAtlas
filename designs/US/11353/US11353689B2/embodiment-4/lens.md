# Camera lens, 14 elements, 80.55 mm, f/1.95

- lens: US11353689B2/embodiment-4
- source: US11353689B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80.55
- f_number: 1.95
- half_field_deg: 18.93
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SZ DJI TECHNOLOGY CO., LTD. from the patent "Lens system, imaging apparatus, and
moving object". It has 14 elements with spherical surfaces only. The focal length is 80.55 mm at
f/1.95, with a half field of 18.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.93 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.293 | 6.5 | 1.90525 / 35.04 | element 1 |
| 2 | 215.832 | 1.5 | air |  |
| 3 | 54.836 | 4.416 | 1.883 / 40.76 | element 2 |
| 4 | 79.859 | 0.4 | air |  |
| 5 | 34.329 | 6.788 | 1.53775 / 74.7 | element 3 |
| 6 | 125.255 | 4.5 | 1.738 / 32.33 | element 4 |
| 7 | 27.129 | 5.081 | air |  |
| 8 | 612.768 | 10.5 | 1.53775 / 74.7 | element 5 |
| 9 | -54.483 | 3.8 | 1.834 / 37.21 | element 6 |
| 10 | -136.953 | 4.193 | air |  |
| 11 | infinity | 5.549 | air | stop in the patent, stop |
| 12 | -55.556 | 2 | 1.69895 / 30.13 | element 7 |
| 13 | -227.706 | 8.574 | 1.883 / 40.76 | element 8 |
| 14 | -71.687 | 0.3 | air |  |
| 15 | 204.756 | 1.8 | 1.56732 / 42.82 | element 9 |
| 16 | 67.611 | 8.051 | 1.90525 / 35.04 | element 10 |
| 17 | 142.857 | 2.133 | air |  |
| 18 | 627.191 | 4.192 | 1.72916 / 54.68 | element 11 |
| 19 | -100 | 1.488 | air |  |
| 20 | 160.224 | 8.851 | 1.883 / 40.76 | element 12 |
| 21 | -34.561 | 2.2 | 1.60342 / 38.03 | element 13 |
| 22 | 134.531 | 6.671 | air |  |
| 23 | -35 | 2.5 | 1.62004 / 36.26 | element 14 |
| 24 | -134.495 | 18.2 | air |  |
| 25 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.0376 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80.55 | mm | 0.322 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 18.93 deg | 27.5 | mm | 0.55 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
