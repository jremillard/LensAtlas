# Camera lens, 15 elements, 10 mm, f/2.5

- lens: US9405108B2/example-2
- source: US9405108B2
- example: Example 2, TABLE-US-00003 in text.md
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
| 1 | 45.7579 | 4.344 | 1.62299 / 58.16 | element 1 |
| 2 | 467.3392 | 0.053 | air |  |
| 3 | 33.115 | 1.076 | 1.618 / 63.33 | element 2 |
| 4 | 16.2843 | 6.223 | air |  |
| 5 | -96.8726 | 0.861 | 1.8 / 29.84 | element 3 |
| 6 | 29.3536 | 12.664 | air |  |
| 7 | -94.9873 | 2.153 | 1.618 / 63.33 | element 4 |
| 8 | 44.2696 | 6.331 | air |  |
| 9 | -80.5721 | 1.728 | 1.618 / 63.33 | element 5 |
| 10 | 42.6826 | 4.694 | 1.53172 / 48.84 | element 6 |
| 11 | -25.0831 | 18.299 | air |  |
| 12 | 27.2603 | 2.418 | 1.62004 / 36.26 | element 7 |
| 13 | 383.5231 | 0 | air |  |
| 14 | 25.6143 | 0.807 | 1.497 / 81.54 | element 8 |
| 15 | 17.5732 | 29.989 | air |  |
| 16 | infinity | 7.399 | air | stop |
| 17 | 161.0274 | 3.875 | 1.497 / 81.54 | element 9 |
| 18 | -14.719 | 0.054 | air |  |
| 19 | -14.7218 | 0.538 | 1.7725 / 49.6 | element 10 |
| 20 | -21.1206 | 0.269 | air |  |
| 21 | 26.7946 | 0.538 | 1.62004 / 36.26 | element 11 |
| 22 | 17.175 | 3.28 | air |  |
| 23 | -12.6915 | 0.935 | 1.7725 / 49.6 | element 12 |
| 24 | 28.6702 | 4.026 | 1.497 / 81.54 | element 13 |
| 25 | -20.9505 | 0 | air |  |
| 26 | 78.4969 | 5.248 | 1.497 / 81.54 | element 14 |
| 27 | -17.114 | 0.27 | air |  |
| 28 | 36.5091 | 3.039 | 1.497 / 81.54 | element 15 |
| 29 | -110.3778 | 9.687 | air |  |
| 30 | infinity | 37.668 | 1.51633 / 64.14 |  |
| 31 | infinity | 1.614 | 1.50847 / 61.19 |  |
| 32 | infinity | 0.005031 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.4 deg | 6.0538 | mm | 0.121 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
