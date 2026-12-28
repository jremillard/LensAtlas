# Camera lens, 10 elements, 51.89 mm, f/1.44

- lens: US8873159B2/embodiment-1
- source: US8873159B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.89
- f_number: 1.44
- half_field_deg: 15.49
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 10
elements with spherical surfaces only. The focal length is 51.89 mm at f/1.44, with a half field of
15.49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.49 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.731 | 5.49 | 1.7725 / 49.6 | element 1 |
| 2 | -116.465 | 0.33 | air |  |
| 3 | 43.335 | 4.34 | 1.7725 / 49.6 | element 2 |
| 4 | 96.839 | 3.82 | air |  |
| 5 | -88.655 | 1.7 | 1.74077 / 27.8 | element 3 |
| 6 | 24.344 | 0.14 | air |  |
| 7 | 24.771 | 7.88 | 1.883 / 40.8 | element 4 |
| 8 | -153.225 | 2 | air |  |
| 9 | 301.299 | 4.42 | 1.84666 / 23.8 | element 5 |
| 10 | -31.575 | 1.2 | 1.83481 / 42.7 | element 6 |
| 11 | 31.575 | 11.309 | air |  |
| 12 | infinity | 3.42 | air | stop in the patent, stop |
| 13 | -26.829 | 4 | 1.76182 / 26.6 | element 7 |
| 14 | 24.609 | 5.9 | 1.883 / 40.8 | element 8 |
| 15 | -33.219 | 2.98 | air |  |
| 16 | 43.349 | 4.72 | 1.883 / 40.8 | element 9 |
| 17 | -76.762 | 1.45 | air |  |
| 18 | -34.953 | 1.4 | 1.56732 / 42.8 | element 10 |
| 19 | -2722.121 | 19.18 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.004792 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.89 | mm | 0.208 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
