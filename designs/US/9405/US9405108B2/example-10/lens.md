# Camera lens, 14 elements, 10 mm, f/2.5

- lens: US9405108B2/example-10
- source: US9405108B2
- example: Example 10, TABLE-US-00020 in text.md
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
| 1 | 52.0248 | 2.292 | 1.7725 / 49.6 | element 1 |
| 2 | -224.496 | 0.81 | air |  |
| 3 | 27.1867 | 0.884 | 1.72916 / 54.68 | element 2 |
| 4 | 12.9092 | 3.868 | air |  |
| 5 | -24.9555 | 0.851 | 1.84666 / 23.78 | element 3 |
| 6 | 33.2739 | 6.805 | air |  |
| 7 | -18.0197 | 0.871 | 1.618 / 63.33 | element 4 |
| 8 | 198.0251 | 3.273 | 1.62004 / 36.26 | element 5 |
| 9 | -16.3825 | 11.435 | air |  |
| 10 | 54.5372 | 2.145 | 1.834 / 37.16 | element 6 |
| 11 | -54.5372 | 0.858 | air |  |
| 12 | -35.5941 | 1.986 | 1.51633 / 64.14 | element 7 |
| 13 | -98.9794 | 26.664 | air |  |
| 14 | 30.3174 | 2.34 | 1.497 / 81.54 | element 8 |
| 15 | -55.7848 | 0.194 | air |  |
| 16 | infinity | 4.642 | air | stop |
| 17 | -34.6819 | 0.595 | 1.51742 / 52.43 | element 9 |
| 18 | 14.9128 | 0.616 | air |  |
| 19 | 90.352 | 2.725 | 1.48749 / 70.23 | element 10 |
| 20 | -8.1243 | 0.277 | air |  |
| 21 | -7.6801 | 1.196 | 1.804 / 46.57 | element 11 |
| 22 | 28.1539 | 3.835 | 1.497 / 81.54 | element 12 |
| 23 | -19.0052 | 0.2 | air |  |
| 24 | 125.33 | 4.457 | 1.497 / 81.54 | element 13 |
| 25 | -12.7151 | 0.472 | air |  |
| 26 | 31.7787 | 2.138 | 1.497 / 81.54 | element 14 |
| 27 | -70.6195 | 7.153 | air |  |
| 28 | infinity | 27.804 | 1.51633 / 64.14 |  |
| 29 | infinity | 1.192 | 1.50847 / 61.19 |  |
| 30 | infinity | 0.001961 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00020 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.3 deg | 4.4685 | mm | 0.0894 | printed | TABLE-US-00020 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 26.2796 | mm | 0.105 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, back focus.
