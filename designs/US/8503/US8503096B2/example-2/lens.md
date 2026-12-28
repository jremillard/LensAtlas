# Camera lens, 7 elements, 30.036 mm, f/1.85

- lens: US8503096B2/example-2
- source: US8503096B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.036
- f_number: 1.85
- half_field_deg: 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Inner focus lens, interchangeable lens
apparatus and camera system". It has 7 elements with spherical surfaces only. The focal length is
30.036 mm at f/1.85, with a half field of 19.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4978 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.3006 | 3.93 | 1.83481 / 42.7 | element 1 |
| 2 | 89.4649 | 0.15 | air |  |
| 3 | 16.073 | 1.0451 | 1.50846 / 56.3 | element 2 |
| 4 | 9.7227 | 5.5268 | air |  |
| 5 | infinity | 4.5341 | air | stop |
| 6 | -11.0948 | 0.7 | 1.78045 / 24.1 | element 3 |
| 7 | 60.9912 | 0.92 | air |  |
| 8 | 85.1352 | 3.7775 | 1.883 / 40.8 | element 4 |
| 9 | -15.843 | 0.1 | air |  |
| 10 | 56.4831 | 2.8 | 1.883 / 40.8 | element 5 |
| 11 | -56.0334 | 1.5 | air |  |
| 12 | -455.8043 | 0.8053 | 1.67347 / 28.7 | element 6 |
| 13 | 18.0168 | 6.98 | air |  |
| 14 | 50.8554 | 3.9051 | 1.883 / 40.8 | element 7 |
| 15 | -41.0073 | 18.404867 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.0362 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.40474 | mm | 0.0736 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.4978 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
