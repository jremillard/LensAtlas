# Camera lens, 9 elements, 15.868 mm, f/1.82

- lens: US10139588B2/example-5
- source: US10139588B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.868
- f_number: 1.82
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It has 9
elements with spherical surfaces only. The focal length is 15.868 mm at f/1.82, with a half field of
20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.43557 | 3.7 | 1.64705 / 33.79 | element 1 |
| 2 | 9.66138 | 2.515 | air |  |
| 3 | infinity | 1.4 | 1.59812 / 61.22 | element 2 |
| 4 | 20.82978 | 4.059 | air |  |
| 5 | 28.61058 | 4.5 | 1.93978 / 34.03 | element 3 |
| 6 | -11.63886 | 1.919 | 1.73858 / 28.07 | element 4 |
| 7 | -4336.58091 | 10 | air |  |
| 8 | infinity | 0.65 | air | stop |
| 9 | 12.47873 | 4.4 | 1.88911 / 39.1 | element 5 |
| 10 | 78.8648 | 0.361 | air |  |
| 11 | infinity | 1.6 | 1.62994 / 35.02 | element 6 |
| 12 | 9.00448 | 1.775 | air |  |
| 13 | 29.67057 | 5.26 | 1.56878 / 62.3 | element 7 |
| 14 | -8.196 | 2 | 1.92384 / 18.81 | element 8 |
| 15 | -18.05102 | 2 | air |  |
| 16 | 72.09957 | 2.8 | 2.00001 / 26.98 | element 9 |
| 17 | -72.09957 | 5 | air |  |
| 18 | infinity | 1 | 1.5168 / 64.2 |  |
| 19 | infinity | 6.515 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.868 | mm | 0.0635 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.0 deg | 5.5 | mm | 0.11 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.74668): a real chief ray at the printed half angle lands at
  5.75 mm (example 5 reaches 5.5 at 19.2 deg), in all five examples; 2ω and Ymax do not agree in the
  patent.
