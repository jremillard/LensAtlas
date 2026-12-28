# Camera lens, 10 elements, 51.84 mm, f/1.44

- lens: US8873159B2/embodiment-2
- source: US8873159B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.84
- f_number: 1.44
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 10
elements with spherical surfaces only. The focal length is 51.84 mm at f/1.44, with a half field of
15.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.683 | 5.69 | 1.8042 / 46.5 | element 1 |
| 2 | -119.113 | 0.1 | air |  |
| 3 | 42.434 | 4.35 | 1.7725 / 49.6 | element 2 |
| 4 | 93.419 | 3.96 | air |  |
| 5 | -80.423 | 1.7 | 1.7552 / 27.5 | element 3 |
| 6 | 24.95 | 0.15 | air |  |
| 7 | 25.468 | 7.93 | 1.883 / 40.8 | element 4 |
| 8 | -113.724 | 2 | air |  |
| 9 | 511.804 | 4.39 | 1.84666 / 23.8 | element 5 |
| 10 | -29.78 | 1.2 | 1.83481 / 42.7 | element 6 |
| 11 | 29.78 | 10.536 | air |  |
| 12 | infinity | 3.32 | air | stop in the patent, stop |
| 13 | -28.408 | 4 | 1.76182 / 26.6 | element 7 |
| 14 | 25.172 | 6.75 | 1.883 / 40.8 | element 8 |
| 15 | -34.54 | 2.96 | air |  |
| 16 | 43.014 | 5.81 | 1.883 / 40.8 | element 9 |
| 17 | -73.337 | 1.27 | air |  |
| 18 | -37.293 | 1.4 | 1.60342 / 38 | element 10 |
| 19 | infinity | 19.18 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | -0.004632 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.84 | mm | 0.207 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
