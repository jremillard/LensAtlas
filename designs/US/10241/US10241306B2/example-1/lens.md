# Telephoto lens, 19 elements, 391.988 mm, f/4.08

- lens: US10241306B2/example-1
- source: US10241306B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.988
- f_number: 4.08
- half_field_deg: 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 19 elements with spherical surfaces only. The focal length is 391.988 mm at
f/4.08, with a half field of 1.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.832 | 12 | 1.48749 / 70.23 | element 1 |
| 2 | 975.891 | 14 | air |  |
| 3 | 76.441 | 14 | 1.43875 / 94.66 | element 2 |
| 4 | 225.601 | 30.254 | air |  |
| 5 | 137.293 | 3.2 | 1.804 / 46.58 | element 3 |
| 6 | 46.986 | 14.5 | 1.43875 / 94.66 | element 4 |
| 7 | 584.139 | 0.819 | air |  |
| 8 | 73.885 | 11.5 | 1.43875 / 94.66 | element 5 |
| 9 | -193.29 | 2.8 | 1.6968 / 55.53 | element 6 |
| 10 | 131.732 | 30.161 | air |  |
| 11 | 170.2 | 6.342 | 1.69895 / 30.13 | element 7 |
| 12 | -126.703 | 1.772 | 1.91082 / 35.25 | element 8 |
| 13 | -2889.433 | 3 | air |  |
| 14 | infinity | 19 | air | stop |
| 15 | 359.25 | 2.1 | 1.8081 / 22.76 | element 9 |
| 16 | -120.79 | 0.85 | 1.7432 / 49.34 | element 10 |
| 17 | 33.468 | 28.4 | air |  |
| 18 | 32.651 | 1 | 1.92286 / 20.88 | element 11 |
| 19 | 25.167 | 5 | 1.48749 / 70.23 | element 12 |
| 20 | -105.351 | 3.6 | air |  |
| 21 | 100.678 | 3 | 1.8081 / 22.76 | element 13 |
| 22 | -47.455 | 0.9 | 1.734 / 51.47 | element 14 |
| 23 | 20.878 | 4.279 | air |  |
| 24 | -33.846 | 0.9 | 1.713 / 53.87 | element 15 |
| 25 | 107.524 | 3.267 | air |  |
| 26 | 45.267 | 6.7 | 1.60342 / 38.03 | element 16 |
| 27 | -32.937 | 2.2 | 1.92286 / 20.88 | element 17 |
| 28 | -56.485 | 0.2 | air |  |
| 29 | 62.735 | 7.5 | 1.738 / 32.26 | element 18 |
| 30 | -28.328 | 2.3 | 1.92286 / 20.88 | element 19 |
| 31 | -84.12 | 32.981381 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.988 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 32.975 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
