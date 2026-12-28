# Camera lens, 14 elements, 10 mm, f/2.5

- lens: US9405108B2/example-7
- source: US9405108B2
- example: Example 7, TABLE-US-00014 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 14 elements with spherical surfaces only. The focal length is 10 mm at
f/2.5, with a half field of 24.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.1672 | 2.57 | 1.63854 / 55.38 | element 1 |
| 2 | -119.3632 | 1.522 | air |  |
| 3 | 28.2685 | 1.054 | 1.7725 / 49.6 | element 2 |
| 4 | 13.3522 | 3.773 | air |  |
| 5 | -22.6907 | 0.851 | 1.80518 / 25.42 | element 3 |
| 6 | 30.2483 | 5.724 | air |  |
| 7 | -16.7245 | 0.871 | 1.63854 / 55.38 | element 4 |
| 8 | -72.0209 | 2.441 | 1.738 / 32.26 | element 5 |
| 9 | -16.5806 | 12.639 | air |  |
| 10 | 40.8653 | 2.529 | 1.72047 / 34.71 | element 6 |
| 11 | -40.8653 | 0.13 | air |  |
| 12 | -35.7758 | 0.758 | 1.62004 / 36.26 | element 7 |
| 13 | -100.5522 | 30.119 | air |  |
| 14 | 33.8872 | 2.758 | 1.497 / 81.54 | element 8 |
| 15 | -50.95 | 0.794 | air |  |
| 16 | infinity | 1.986 | air | stop |
| 17 | -20.9424 | 1.162 | 1.51742 / 52.43 | element 9 |
| 18 | 16.4127 | 0.583 | air |  |
| 19 | 56.7932 | 3.028 | 1.48749 / 70.23 | element 10 |
| 20 | -8.262 | 0.021 | air |  |
| 21 | -8.1912 | 1.196 | 1.788 / 47.37 | element 11 |
| 22 | 43.9783 | 3.875 | 1.497 / 81.54 | element 12 |
| 23 | -17.3897 | 0.081 | air |  |
| 24 | 77.6965 | 4.212 | 1.497 / 81.54 | element 13 |
| 25 | -15.0184 | 0.475 | air |  |
| 26 | 43.2833 | 1.986 | 1.497 / 81.54 | element 14 |
| 27 | -57.6954 | 7.164 | air |  |
| 28 | infinity | 27.804 | 1.51633 / 64.14 |  |
| 29 | infinity | 1.192 | 1.50847 / 61.19 |  |
| 30 | infinity | 0.001507 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.3 deg | 4.4685 | mm | 0.0894 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
