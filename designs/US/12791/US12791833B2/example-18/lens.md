# Camera lens, 11 elements, 8.24 mm, f/5.61

- lens: US12791833B2/example-18
- source: US12791833B2
- example: Example 18, TABLE-US-00038 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.24
- f_number: 5.61
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 8.24 mm at f/5.61, with a half field
of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.7908 | 1 | 1.85478 / 24.8 | element 1 |
| 2 | 6.2829 | 1.6931 | air |  |
| 3 | 49.8056 | 1.0002 | 1.7995 / 42.32 | element 2 |
| 4 | 9.4604 | 1.2114 | air |  |
| 5 | 42.7513 | 1.0102 | 1.618 / 63.32 | element 3 |
| 6 | 7.4279 | 3.5203 | 1.834 / 37.17 | element 4 |
| 7 | -14.1957 | 0.1001 | air |  |
| 8 | 7.1804 | 0.9999 | 1.52841 / 76.45 | element 5 |
| 9 | 3.4866 | 0.9765 | air |  |
| 10 | 5.9136 | 1.9661 | 1.834 / 37.17 | element 6 |
| 11 | 7.5942 | 1.3451 | air |  |
| 12 | infinity | 0.4998 | air | stop |
| 13 | -16.6079 | 2.3213 | 1.69931 / 51.12 | element 7 |
| 14 | -5.5862 | 0.0998 | air |  |
| 15 | 26.2286 | 1.8454 | 1.89286 / 20.36 | element 8 |
| 16 | 9.101 | 0.4999 | air |  |
| 17 | 15.28 | 4.0814 | 1.497 / 81.54 | element 9 |
| 18 | -7.4686 | 0.7498 | 1.80518 / 25.42 | element 10 |
| 19 | -12.872 | 3.7849 | air |  |
| 20 | -932.5401 | 2.3809 | 1.8044 / 39.59 | element 11 |
| 21 | -20.6233 | 4 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 2 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.3545 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.24 | mm | 0.033 | printed | TABLE-US-00038 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.34 | mm | 0.0294 | printed | TABLE-US-00038 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
