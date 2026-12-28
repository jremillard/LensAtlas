# Camera lens, 15 elements, 73.18 mm, f/1.86

- lens: US12831104B2/example-7
- source: US12831104B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 73.18
- f_number: 1.86
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 15 elements with spherical surfaces only. The focal length
is 73.18 mm at f/1.86, with a half field of 16.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.4025 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.3436 | 3.855 | 1.9229 / 18.9 | element 1 |
| 2 | 240.9219 | 0.1 | air |  |
| 3 | 109.1989 | 5.811 | 1.7495 / 35.28 | element 2 |
| 4 | -148.8703 | 1 | 1.9229 / 20.88 | element 3 |
| 5 | 100 | 11.212 | air |  |
| 6 | 40.0083 | 1 | 1.9037 / 31.31 | element 4 |
| 7 | 23.8536 | 8.324 | 1.6968 / 55.53 | element 5 |
| 8 | 541.8771 | 3.546 | air |  |
| 9 | infinity | 2.242 | air | stop |
| 10 | -102.6387 | 2.695 | 1.859 / 22.73 | element 6 |
| 11 | -47.9027 | 1.94 | 1.553 / 55.07 | element 7 |
| 12 | 32.6973 | 21.558 | air |  |
| 13 | 34.278 | 7.412 | 1.7015 / 41.24 | element 8 |
| 14 | -122.6095 | 0.204 | air |  |
| 15 | -30343.067 | 1.113 | 1.9537 / 32.32 | element 9 |
| 16 | 31.2978 | 6.189 | 1.7639 / 48.49 | element 10 |
| 17 | -1254.1635 | 1.4 | air |  |
| 18 | 141.835 | 5 | 1.5378 / 74.7 | element 11 |
| 19 | -48.4566 | 1 | 1.6398 / 34.47 | element 12 |
| 20 | 90.6288 | 2.112 | air |  |
| 21 | 240.5167 | 1.001 | 1.8548 / 24.8 | element 13 |
| 22 | 37.9682 | 0.1 | air |  |
| 23 | 37.4387 | 12.07 | 2.0007 / 25.46 | element 14 |
| 24 | -277.6337 | 5.753 | air |  |
| 25 | -23.7721 | 1.076 | 1.673 / 38.26 | element 15 |
| 26 | -96.5381 | 9 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 28 | infinity | 1.007556 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.18 | mm | 0.293 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.006 | mm | 0.0366 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
