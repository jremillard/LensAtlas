# Camera lens, 16 elements, 10 mm, f/2.5

- lens: US9405108B2/example-4
- source: US9405108B2
- example: Example 4, TABLE-US-00008 in text.md
- type: camera lens
- elements: 16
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
display device". It has 16 elements with spherical surfaces only. The focal length is 10 mm at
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
| 1 | 47.6244 | 4.17 | 1.62299 / 58.16 | element 1 |
| 2 | 342.8017 | 0.107 | air |  |
| 3 | 38.4051 | 1.147 | 1.618 / 63.33 | element 2 |
| 4 | 17.8824 | 4.848 | air |  |
| 5 | 82.6651 | 0.965 | 1.71299 / 53.87 | element 3 |
| 6 | 22.3424 | 6.268 | air |  |
| 7 | -25.5241 | 0.857 | 1.618 / 63.33 | element 4 |
| 8 | 195.3033 | 6.954 | air |  |
| 9 | -57.4995 | 0.97 | 1.84661 / 23.78 | element 5 |
| 10 | 36.2694 | 6.107 | 1.7495 / 35.33 | element 6 |
| 11 | -28.6044 | 15.673 | air |  |
| 12 | 36.6738 | 2.742 | 1.71736 / 29.52 | element 7 |
| 13 | -286.0788 | 1.765 | air |  |
| 14 | 34.3412 | 0.804 | 1.497 / 81.54 | element 8 |
| 15 | 18.7183 | 34.389 | air |  |
| 16 | infinity | 8.975 | air | stop |
| 17 | 139.0259 | 2.143 | 1.497 / 81.54 | element 9 |
| 18 | -29.3123 | 0.931 | air |  |
| 19 | -27.4161 | 0.536 | 1.788 / 47.37 | element 10 |
| 20 | 27.6022 | 0.493 | air |  |
| 21 | 61.9035 | 2.88 | 1.51742 / 52.43 | element 11 |
| 22 | -16.0045 | 0.454 | air |  |
| 23 | -12.994 | 0.648 | 1.788 / 47.37 | element 12 |
| 24 | 27.7002 | 3.574 | 1.618 / 63.33 | element 13 |
| 25 | -25.4591 | 0 | air |  |
| 26 | 65.3022 | 3.855 | 1.618 / 63.33 | element 14 |
| 27 | -21.3736 | 0.269 | air |  |
| 28 | 46.6856 | 0.755 | 1.71299 / 53.87 | element 15 |
| 29 | 21.6274 | 4.635 | 1.497 / 81.54 | element 16 |
| 30 | -37.7068 | 9.646 | air |  |
| 31 | infinity | 37.509 | 1.51633 / 64.14 |  |
| 32 | infinity | 1.608 | 1.50847 / 61.19 |  |
| 33 | infinity | 0.004183 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.4 deg | 6.0282 | mm | 0.121 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
