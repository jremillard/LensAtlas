# Telephoto lens, 20 elements, 88.2 mm, f/2.85

- lens: US10914963B2/example-1
- source: US10914963B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88.2
- f_number: 2.85
- half_field_deg: 6.92
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Macro lens and image pickup apparatus using
the same". It has 20 elements with spherical surfaces only. The focal length is 88.2 mm at f/2.85,
with a half field of 6.92 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.525 | 5.42 | 1.7859 / 44.2 | element 1 |
| 2 | -147.78 | 1.66 | air |  |
| 3 | 72.356 | 6 | 1.497 / 81.54 | element 2 |
| 4 | -74.014 | 0.26 | air |  |
| 5 | -70.34 | 1.8 | 1.8 / 29.84 | element 3 |
| 6 | 311.675 | 0.15 | air |  |
| 7 | 46.351 | 4.03 | 1.497 / 81.54 | element 4 |
| 8 | 179.178 | 2.51 | air |  |
| 9 | -293.699 | 1.5 | 1.618 / 63.4 | element 5 |
| 10 | 32.214 | 2.58 | air |  |
| 11 | -208.575 | 1.3 | 1.72047 / 34.71 | element 6 |
| 12 | 20.687 | 0.01 | 1.56384 / 60.67 | element 7 |
| 13 | 20.687 | 4.14 | 1.8081 / 22.76 | element 8 |
| 14 | 66.434 | 21.67 | air |  |
| 15 | infinity | 0.63 | air | stop |
| 16 | -998.602 | 2.83 | 1.48749 / 70.23 | element 9 |
| 17 | -82.031 | 19.17 | air |  |
| 18 | 62.385 | 3.79 | 1.6968 / 55.53 | element 10 |
| 19 | -70.642 | 0.15 | air |  |
| 20 | 72.07 | 4.63 | 1.618 / 63.4 | element 11 |
| 21 | -34.539 | 0.01 | 1.56384 / 60.67 | element 12 |
| 22 | -34.539 | 1.3 | 1.85478 / 24.8 | element 13 |
| 23 | -170.763 | 5 | air |  |
| 24 | -129.298 | 1.2 | 1.68893 / 31.07 | element 14 |
| 25 | 51.629 | 9.3 | air |  |
| 26 | -60.327 | 3.83 | 1.8081 / 22.76 | element 15 |
| 27 | -19.921 | 0.01 | 1.56384 / 60.67 | element 16 |
| 28 | -19.921 | 1.2 | 1.6223 / 53.17 | element 17 |
| 29 | 30.728 | 2.54 | air |  |
| 30 | -185.329 | 1.2 | 1.85478 / 24.8 | element 18 |
| 31 | 94.973 | 2.5 | air |  |
| 32 | 74.693 | 5.37 | 1.7859 / 44.2 | element 19 |
| 33 | -84.211 | 0.15 | air |  |
| 34 | 55.425 | 4.38 | 1.788 / 47.37 | element 20 |
| 35 | -204.302 | 28.22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.2 | mm | 0.353 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
