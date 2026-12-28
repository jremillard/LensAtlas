# Camera lens, 6 elements, 5.7 mm, f/2

- lens: US8054562B2/example-12
- source: US8054562B2
- example: Example 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 2
- half_field_deg: 26.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 5.7 mm at f/2, with a half field of 26.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.11 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 3.03 | 1.15 | air |  |
| 3 | 10.98 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -17.03 | 0.95 | air |  |
| 5 | -13.49 | 1.2 | 1.8467 / 23.8 | element 3 |
| 6 | 11.16 | 0.45 | air |  |
| 7 | infinity | 0.04 | air | stop |
| 8 | infinity | 2.9 | 1.755 / 52.3 | element 4 |
| 9 | -5.37 | 0.15 | air |  |
| 10 | 8.87 | 3.5 | 1.755 / 52.3 | element 5 |
| 11 | -8.87 | 1 | air |  |
| 12 | -7 | 0.8 | 1.9229 / 18.9 | element 6 |
| 13 | -73.6 | 3.35 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 4.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 4.35804): the patent defines Bf as air-equivalent; the table
  gives 4.22 (the program's geometric reading 4.36), printed 4.3.
