# Telephoto lens, 18 elements, 392.007 mm, f/4.07

- lens: US10241306B2/example-2
- source: US10241306B2
- example: Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.007
- f_number: 4.07
- half_field_deg: 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 18 elements with spherical surfaces only. The focal length is 392.007 mm at
f/4.07, with a half field of 1.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.727 | 10.5 | 1.48749 / 70.23 | element 1 |
| 2 | 651.737 | 15.541 | air |  |
| 3 | 71.134 | 16.724 | 1.43875 / 94.66 | element 2 |
| 4 | 362.718 | 26.42 | air |  |
| 5 | 158.408 | 3.2 | 1.6968 / 55.53 | element 3 |
| 6 | 41.4 | 14.5 | 1.43875 / 94.66 | element 4 |
| 7 | 414.878 | 1.116 | air |  |
| 8 | 61.312 | 11.5 | 1.43875 / 94.66 | element 5 |
| 9 | -114.766 | 3 | 1.7725 / 49.6 | element 6 |
| 10 | 72.164 | 30.845 | air |  |
| 11 | 89.837 | 7 | 1.60342 / 38.03 | element 7 |
| 12 | -1077.583 | 3.5 | air |  |
| 13 | infinity | 20.4 | air | stop |
| 14 | 379.994 | 2.1 | 1.8081 / 22.76 | element 8 |
| 15 | -187.856 | 0.8 | 1.713 / 53.87 | element 9 |
| 16 | 31.756 | 27.948 | air |  |
| 17 | 29.444 | 1 | 1.92119 / 23.96 | element 10 |
| 18 | 23.133 | 5.053 | 1.48749 / 70.23 | element 11 |
| 19 | -127.088 | 3.6 | air |  |
| 20 | 188.909 | 3 | 1.85478 / 24.8 | element 12 |
| 21 | -42.257 | 0.9 | 1.6968 / 55.53 | element 13 |
| 22 | 20.229 | 4.624 | air |  |
| 23 | -30.088 | 0.9 | 1.6968 / 55.53 | element 14 |
| 24 | 172.684 | 3.3 | air |  |
| 25 | 45.787 | 6.751 | 1.62004 / 36.26 | element 15 |
| 26 | -30.959 | 2.5 | 1.92286 / 20.88 | element 16 |
| 27 | -45.012 | 0.1 | air |  |
| 28 | 64.53 | 7.523 | 1.61293 / 37 | element 17 |
| 29 | -27.877 | 2.5 | 1.92286 / 20.88 | element 18 |
| 30 | -70.103 | 31.644899 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.007 | mm | 1.57 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 31.63 | mm | 0.196 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
