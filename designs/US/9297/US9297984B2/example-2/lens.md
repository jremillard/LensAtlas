# Telephoto lens, 16 elements, 293.991 mm, f/3.79

- lens: US9297984B2/example-2
- source: US9297984B2
- example: Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.991
- f_number: 3.79
- half_field_deg: 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus using the same". It has 16 elements with spherical surfaces only. The focal length is
293.991 mm at f/3.79, with a half field of 2.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.053 | 6.5 | 1.48749 / 70.23 | element 1 |
| 2 | 524.363 | 9 | air |  |
| 3 | 54.665 | 11.5 | 1.497 / 81.54 | element 2 |
| 4 | 227.526 | 2 | 1.83481 / 42.71 | element 3 |
| 5 | 127.067 | 22 | air |  |
| 6 | 65.938 | 2 | 1.801 / 34.97 | element 4 |
| 7 | 30.235 | 11.51 | 1.497 / 81.54 | element 5 |
| 8 | 333.862 | 13.109 | air |  |
| 9 | 101.957 | 6.63 | 1.84666 / 23.78 | element 6 |
| 10 | -55.37 | 2 | 1.801 / 34.97 | element 7 |
| 11 | 150.959 | 1.85 | air |  |
| 12 | -226.65 | 1.5 | 1.8 / 29.84 | element 8 |
| 13 | 137.511 | 18.804 | air |  |
| 14 | infinity | 6 | air | stop |
| 15 | -172.777 | 2.409 | 1.84666 / 23.78 | element 9 |
| 16 | -40.436 | 0.1 | air |  |
| 17 | -42.309 | 0.9 | 1.7725 / 49.6 | element 10 |
| 18 | 40.347 | 35.785 | air |  |
| 19 | 68.843 | 3.787 | 1.883 / 40.76 | element 11 |
| 20 | -129.27 | 0.954 | air |  |
| 21 | -70.637 | 1 | 1.92286 / 18.9 | element 12 |
| 22 | -1887.125 | 0.1 | air |  |
| 23 | 65.708 | 4 | 1.60311 / 60.64 | element 13 |
| 24 | -108.573 | 2.5 | air |  |
| 25 | 123.098 | 3.866 | 1.71736 / 29.52 | element 14 |
| 26 | -41.995 | 0.1 | air |  |
| 27 | -41.898 | 1 | 1.883 / 40.76 | element 15 |
| 28 | 43.554 | 16.332 | air |  |
| 29 | -94.313 | 2.61 | 1.60342 / 38.03 | element 16 |
| 30 | -44.999 | 38.72103 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.991 | mm | 1.18 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.733 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.15 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
