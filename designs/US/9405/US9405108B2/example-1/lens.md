# Camera lens, 15 elements, 10 mm, f/2.5

- lens: US9405108B2/example-1
- source: US9405108B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 10 mm at
f/2.5, with a half field of 31.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.9343 | 3.715 | 1.62299 / 58.16 | element 1 |
| 2 | infinity | 0.107 | air |  |
| 3 | 39.2386 | 1.148 | 1.618 / 63.33 | element 2 |
| 4 | 19.4267 | 3.886 | air |  |
| 5 | 61.3212 | 0.966 | 1.71299 / 53.87 | element 3 |
| 6 | 23.6763 | 5.903 | air |  |
| 7 | -30.5448 | 0.858 | 1.618 / 63.33 | element 4 |
| 8 | 81.9992 | 15.342 | air |  |
| 9 | infinity | 0.971 | 1.84661 / 23.78 | element 5 |
| 10 | 27.2828 | 6.802 | 1.72047 / 34.71 | element 6 |
| 11 | -44.9101 | 14.078 | air |  |
| 12 | 35.6924 | 3.256 | 1.6727 / 32.1 | element 7 |
| 13 | -164.3529 | 5.921 | air |  |
| 14 | 39.5138 | 0.805 | 1.497 / 81.54 | element 8 |
| 15 | 16.1272 | 24.171 | air |  |
| 16 | infinity | 8.985 | air | stop |
| 17 | 132.4478 | 2.145 | 1.497 / 81.54 | element 9 |
| 18 | -25.7826 | 0.776 | air |  |
| 19 | -27.4801 | 0.536 | 1.61772 / 49.81 | element 10 |
| 20 | 27.4801 | 0.579 | air |  |
| 21 | 103.8717 | 2.379 | 1.48749 / 70.23 | element 11 |
| 22 | -16.3936 | 0.473 | air |  |
| 23 | -12.5784 | 0.649 | 1.7725 / 49.6 | element 12 |
| 24 | 52.1011 | 3.203 | 1.497 / 81.54 | element 13 |
| 25 | -18.137 | 3.093 | air |  |
| 26 | 252.4568 | 4.204 | 1.497 / 81.54 | element 14 |
| 27 | -18.6515 | 0.269 | air |  |
| 28 | 52.7115 | 2.898 | 1.497 / 81.54 | element 15 |
| 29 | -52.7115 | 9.661 | air |  |
| 30 | infinity | 37.55 | 1.51633 / 64.14 |  |
| 31 | infinity | 1.609 | 1.50847 / 61.19 |  |
| 32 | infinity | 0.00281 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.4 deg | 6.0348 | mm | 0.121 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
