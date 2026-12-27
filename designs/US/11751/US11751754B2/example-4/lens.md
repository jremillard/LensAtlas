# Telephoto lens, 11 elements, 0.98 mm, f/4.43

- lens: US11751754B2/example-4
- source: US11751754B2
- example: Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.98
- f_number: 4.43
- half_field_deg: 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Objective optical system, image pickup
apparatus, endoscope and endoscope system". It has 11 elements with spherical surfaces only. The
focal length is 0.98 mm at f/4.43, with a half field of 6.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.31 | 1.883 / 40.76 | element 1 |
| 2 | 1.185 | 1.4966 | air |  |
| 3 | -2.5987 | 0.2782 | 1.883 / 40.76 | element 2 |
| 4 | 1.8543 | 0.8726 | 1.80518 / 25.42 | element 3 |
| 5 | -3.1589 | 0.4373 | air |  |
| 6 | -4.4343 | 0.5238 | 1.51633 / 64.14 | element 4 |
| 7 | -2.0077 | 0.2805 | 1.883 / 40.76 | element 5 |
| 8 | -2.1264 | 1.57194 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 2.2209 | 0.4113 | 1.48749 / 70.23 | element 6 |
| 11 | -2.6888 | 0.2805 | 1.74077 / 27.79 | element 7 |
| 12 | -16.1353 | 0.2103 | air |  |
| 13 | -9.7228 | 0.2805 | 1.48749 / 70.23 | element 8 |
| 14 | 1.9879 | 0.1414 | air |  |
| 15 | 2.9777 | 0.7659 | 1.51742 / 52.43 | element 9 |
| 16 | -1.6381 | 0.2805 | 1.95906 / 17.47 | element 10 |
| 17 | -2.4236 | 0.0542 | air |  |
| 18 | infinity | 0.2828 | 1.744 / 44.78 | element 11 |
| 19 | -8.2626 | 0.6812 | air |  |
| 20 | infinity | 5.2147 | 1.63854 / 55.38 |  |
| 21 | infinity | -0.054355 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.98 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.1 deg | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
