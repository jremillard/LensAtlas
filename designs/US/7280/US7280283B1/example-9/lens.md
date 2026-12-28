# Camera lens, 7 elements, 1 mm, f/8.88

- lens: US7280283B1/example-9
- source: US7280283B1
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 8.88
- half_field_deg: 34.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Endoscopic objective optical system, and
imaging system using the same". It has 7 elements with spherical surfaces only. The focal length is
1 mm at f/8.88, with a half field of 34.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 14.8973 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.0185 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2979 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.2128 | air |  |
| 3 | 3.0953 | 0.1915 | 1.883 / 40.76 | element 1 |
| 4 | 0.9805 | 0.1916 | air |  |
| 5 | infinity | 2.38 | 1.883 / 40.76 |  |
| 6 | infinity | 0.0128 | air | stop |
| 7 | infinity | 0.6385 | 1.72916 / 54.68 | element 2 |
| 8 | -1.8937 | 0.2979 | air |  |
| 9 | 2.0182 | 0.4522 | 1.7725 / 49.6 | element 3 |
| 10 | infinity | 0.2128 | air |  |
| 11 | -2.5538 | 0.4256 | 1.7552 / 27.51 | element 4 |
| 12 | 3.5902 | 0.1787 | air |  |
| 13 | infinity | 0.5472 | 1.72916 / 54.68 | element 5 |
| 14 | -1.3625 | 0.0851 | air |  |
| 15 | 3.3306 | 0.6342 | 1.51823 / 58.9 | element 6 |
| 16 | -0.7834 | 0.2128 | 1.71736 / 29.52 | element 7 |
| 17 | -5.2313 | 0.1146 | air |  |
| 18 | infinity | 0.681 | 1.514 / 75 |  |
| 19 | infinity | 0.0085 | 1.51 / 63 |  |
| 20 | infinity | 0.2128 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.0128 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.0185 deg | 0.641 | mm | 0.0128 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
