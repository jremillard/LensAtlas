# Camera lens, 15 elements, 1 mm, f/1.9

- lens: US9470873B2/example-5
- source: US9470873B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
29.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.33402 | 0.1711 | 1.83481 / 42.73 | element 1 |
| 2 | -48.93901 | 0.0069 | air |  |
| 3 | 1.55268 | 0.0759 | 1.497 / 81.54 | element 2 |
| 4 | 0.68495 | 0.3327 | air |  |
| 5 | -2.12081 | 0.0517 | 1.84661 / 23.78 | element 3 |
| 6 | 1.21855 | 0.3347 | air |  |
| 7 | -2.70673 | 0.2152 | 1.90366 / 31.32 | element 4 |
| 8 | -1.47883 | 0.1355 | air |  |
| 9 | 1.40344 | 0.1655 | 1.90366 / 31.32 | element 5 |
| 10 | 92.44075 | 0.2028 | air |  |
| 11 | -10.94866 | 0.0517 | 1.57501 / 41.5 | element 6 |
| 12 | 1.82655 | 0.1391 | air |  |
| 13 | -1.30215 | 0.0533 | 1.84661 / 23.78 | element 7 |
| 14 | -3.5851 | 0.1054 | 1.497 / 81.54 | element 8 |
| 15 | -1.70774 | 0.0069 | air |  |
| 16 | -10.07788 | 0.1179 | 1.84661 / 23.78 | element 9 |
| 17 | -1.65891 | 0.0793 | air |  |
| 18 | infinity | 0.2299 | air | stop |
| 19 | 3.24109 | 0.0842 | 1.804 / 46.57 | element 10 |
| 20 | -15.80457 | 0.2405 | air |  |
| 21 | 11.06169 | 0.0414 | 1.62588 / 35.7 | element 11 |
| 22 | 1.15339 | 0.0512 | air |  |
| 23 | 2.78348 | 0.3185 | 1.497 / 81.54 | element 12 |
| 24 | -0.64664 | 0.0939 | 1.84661 / 23.78 | element 13 |
| 25 | -1.39621 | 0.0069 | air |  |
| 26 | -13.11757 | 0.0727 | 1.57099 / 50.8 | element 14 |
| 27 | -3.33589 | 0.376 | air |  |
| 28 | -257.55638 | 0.1632 | 1.58913 / 61.14 | element 15 |
| 29 | -1.45735 | 0.8768 | air |  |
| 30 | infinity | 0.0793 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.2759 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
