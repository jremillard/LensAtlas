# Camera lens, 8 elements, 16.489 mm, f/1.86

- lens: US8503096B2/example-4
- source: US8503096B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.489
- f_number: 1.86
- half_field_deg: 33.27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Inner focus lens, interchangeable lens
apparatus and camera system". It has 8 elements with spherical surfaces only. The focal length is
16.489 mm at f/1.86, with a half field of 33.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.2665 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 417.2659 | 1.4067 | 1.48749 / 70.4 | element 1 |
| 2 | 15.9522 | 16.89 | air |  |
| 3 | 25.4124 | 4.2 | 1.79015 / 47.8 | element 2 |
| 4 | -66.8989 | 0.25 | air |  |
| 5 | 13.2095 | 1.2 | 1.48749 / 70.4 | element 3 |
| 6 | 9.1361 | 5.4163 | air |  |
| 7 | infinity | 4.71 | air | stop |
| 8 | -9.5345 | 0.85 | 1.63102 / 31.7 | element 4 |
| 9 | 43.3024 | 4.4806 | 1.73601 / 53.8 | element 5 |
| 10 | -14.1059 | 0.15 | air |  |
| 11 | 143.1496 | 2.8416 | 1.83481 / 42.7 | element 6 |
| 12 | -34.8374 | 1.526 | air |  |
| 13 | 33.3454 | 0.77 | 1.90426 / 22.5 | element 7 |
| 14 | 16.6838 | 5.5536 | air |  |
| 15 | 26.5504 | 4.3884 | 1.7725 / 49.6 | element 8 |
| 16 | -106.122 | 17.309407 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.4891 | mm | 0.066 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.30921 | mm | 0.0692 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.2665 deg | 9.87 | mm | 0.197 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
