# Camera lens, 15 elements, 10 mm, f/2.5

- lens: US9405108B2/example-5
- source: US9405108B2
- example: Example 5, TABLE-US-00010 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 10 mm at
f/2.5, with a half field of 28.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.0437 | 3.35 | 1.67003 / 47.23 | element 1 |
| 2 | 330.2142 | 0.097 | air |  |
| 3 | 34.7902 | 1.015 | 1.62299 / 58.16 | element 2 |
| 4 | 16.7348 | 3.911 | air |  |
| 5 | 117.0256 | 0.89 | 1.62041 / 60.29 | element 3 |
| 6 | 22.4972 | 4.23 | air |  |
| 7 | -32.0741 | 0.774 | 1.62299 / 58.16 | element 4 |
| 8 | 60.4108 | 11.67 | air |  |
| 9 | -119.2924 | 0.779 | 1.84661 / 23.78 | element 5 |
| 10 | 24.8416 | 5.371 | 1.738 / 32.26 | element 6 |
| 11 | -37.261 | 15.386 | air |  |
| 12 | 34.9176 | 2.678 | 1.7495 / 35.28 | element 7 |
| 13 | -188.1975 | 6.73 | air |  |
| 14 | 25.4222 | 0.725 | 1.48749 / 70.23 | element 8 |
| 15 | 14.8481 | 21.43 | air |  |
| 16 | infinity | 7.735 | air | stop |
| 17 | 113.1459 | 2.379 | 1.497 / 81.54 | element 9 |
| 18 | -24.3331 | 0.941 | air |  |
| 19 | -21.3273 | 0.532 | 1.7432 / 49.34 | element 10 |
| 20 | 26.4153 | 0.45 | air |  |
| 21 | 65.3902 | 3.128 | 1.51633 / 64.14 | element 11 |
| 22 | -13.4188 | 0.28 | air |  |
| 23 | -11.7678 | 0.633 | 1.7725 / 49.6 | element 12 |
| 24 | 71.536 | 3.486 | 1.497 / 81.54 | element 13 |
| 25 | -18.6012 | 0.793 | air |  |
| 26 | 124.6524 | 4.046 | 1.497 / 81.54 | element 14 |
| 27 | -17.0531 | 0.244 | air |  |
| 28 | 39.7147 | 2.683 | 1.497 / 81.54 | element 15 |
| 29 | -63.1218 | 8.717 | air |  |
| 30 | infinity | 33.841 | 1.51633 / 64.14 |  |
| 31 | infinity | 1.45 | 1.50847 / 61.19 |  |
| 32 | infinity | 0.002766 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.9 deg | 5.4388 | mm | 0.109 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
