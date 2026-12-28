# Telephoto lens, 16 elements, 132.3 mm, f/1.8

- lens: US8941921B2/example-3
- source: US8941921B2
- example: Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 132.3
- f_number: 1.8
- half_field_deg: 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 16 elements with spherical surfaces only. The focal length
is 132.3 mm at f/1.8, with a half field of 9.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.8339 | 11 | 1.603001 / 65.46 | element 1 |
| 2 | -592.6523 | 0.2 | air |  |
| 3 | 84.1919 | 13 | 1.49782 / 82.51 | element 2 |
| 4 | -203.6824 | 3 | 1.6727 / 32.11 | element 3 |
| 5 | 331.1476 | 0.2 | air |  |
| 6 | 59.7075 | 3 | 1.834807 / 42.72 | element 4 |
| 7 | 32.0183 | 14 | 1.618 / 63.37 | element 5 |
| 8 | 129.9551 | 5.19 | air |  |
| 9 | -417.2325 | 2.5 | 1.804 / 46.57 | element 6 |
| 10 | 74.2498 | 1.659 | air |  |
| 11 | 141.2688 | 5 | 1.84666 / 23.78 | element 7 |
| 12 | -201.1402 | 2 | 1.603001 / 65.46 | element 8 |
| 13 | 42.5251 | 17.021 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | 156.9902 | 1.8 | 1.90366 / 31.27 | element 9 |
| 16 | 30 | 8 | 1.816 / 46.62 | element 10 |
| 17 | -234.0935 | 2 | air |  |
| 18 | 403.6661 | 5 | 2.00069 / 25.45 | element 11 |
| 19 | -56.0817 | 1.5 | 1.548141 / 45.79 | element 12 |
| 20 | 34.7886 | 6.892 | air |  |
| 21 | -37.108 | 1.5 | 1.548141 / 45.79 | element 13 |
| 22 | -545.2217 | 7.499 | air |  |
| 23 | 97.2472 | 6 | 1.603001 / 65.46 | element 14 |
| 24 | -48.6236 | 0.1 | air |  |
| 25 | 74.0949 | 8 | 1.49782 / 82.51 | element 15 |
| 26 | -40.5063 | 2 | 1.61293 / 36.96 | element 16 |
| 27 | -788.8992 | 42.437936 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 132.3 | mm | 0.529 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42.4 | mm | 0.17 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.2 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
