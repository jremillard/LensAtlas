# Camera lens, 6 elements, 1 mm, f/9.28

- lens: US7280283B1/example-15
- source: US7280283B1
- example: Example 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 9.28
- half_field_deg: 33.97
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Endoscopic objective optical system, and
imaging system using the same". It has 6 elements with spherical surfaces only. The focal length is
1 mm at f/9.28, with a half field of 33.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 13.7201 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.9725 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2744 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.196 | air |  |
| 3 | 1.99 | 0.196 | 1.883 / 40.76 | element 1 |
| 4 | 0.6323 | 0.1646 | air |  |
| 5 | infinity | 0.0118 | air |  |
| 6 | infinity | 2.156 | 1.883 / 40.76 |  |
| 7 | infinity | 0.0118 | air | stop |
| 8 | infinity | 0.2413 | 1.72916 / 54.68 | element 2 |
| 9 | -1.1327 | 0.2744 | air |  |
| 10 | 1.3801 | 0.5096 | 1.883 / 40.76 | element 3 |
| 11 | -2.7705 | 0.2352 | 1.74077 / 27.79 | element 4 |
| 12 | 0.7895 | 0.1764 | air |  |
| 13 | infinity | 0.2352 | 1.518 / 74.6 |  |
| 14 | infinity | 0.0392 | air |  |
| 15 | 3.2999 | 0.196 | 1.92286 / 18.9 | element 5 |
| 16 | 1.5997 | 0.588 | 1.51633 / 64.14 | element 6 |
| 17 | -1.7023 | 0.1764 | air |  |
| 18 | infinity | 0.3959 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.392 | 1.6135 / 50.2 |  |
| 20 | infinity | 0.0021 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.9725 deg | 0.639 | mm | 0.0128 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
