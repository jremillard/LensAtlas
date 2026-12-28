# Camera lens, 16 elements, 55 mm, f/4.12

- lens: US7336429B2/example-2
- source: US7336429B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55
- f_number: 4.12
- half_field_deg: 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 55 mm at f/4.12, with a half field of 15.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.555 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.7087 | 2 | 1.84666 | element 1 |
| 2 | 57.5735 | 5.5745 | 1.49782 | element 2 |
| 3 | -222.0109 | 10.3 | air |  |
| 4 | 63.6511 | 3.839 | 1.48749 | element 3 |
| 5 | 1451.7746 | 2.4186 | air |  |
| 6 | -118.8637 | 1.2 | 1.772499 | element 4 |
| 7 | 33.5785 | 3.2606 | air |  |
| 8 | -27.6308 | 1.2 | 1.772499 | element 5 |
| 9 | 27.4073 | 3.5535 | 1.84666 | element 6 |
| 10 | -169.046 | 18.99366 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 120.6398 | 3.2381 | 1.595509 | element 7 |
| 13 | -49.3276 | 0.2 | air |  |
| 14 | 66.106 | 4.5917 | 1.49782 | element 8 |
| 15 | -28.9658 | 1.2 | 1.84666 | element 9 |
| 16 | -67.2049 | 0.2 | air |  |
| 17 | 21.0635 | 3.0894 | 1.595509 | element 10 |
| 18 | 39.6345 | 7.5924 | air |  |
| 19 | 850.6075 | 1.1 | 1.84666 | element 11 |
| 20 | 34.7015 | 3.3055 | 1.48749 | element 12 |
| 21 | -54.7399 | 3 | air |  |
| 22 | 139.2837 | 2.643 | 1.805181 | element 13 |
| 23 | -32.2926 | 1.1 | 1.8044 | element 14 |
| 24 | 30.489 | 7.6355 | air |  |
| 25 | 32.0587 | 3.2001 | 1.595509 | element 15 |
| 26 | -107.8477 | 2.2346 | air |  |
| 27 | -18.0875 | 1.1 | 1.7725 | element 16 |
| 28 | -35.7802 | 40.829641 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55 | mm | 0.22 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
