# Camera lens, 15 elements, 1 mm, f/1.9

- lens: US9470873B2/example-1
- source: US9470873B2
- example: Example 1, TABLE-US-00001 in text.md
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
| 1 | 3.11242 | 0.1817 | 1.83481 / 42.73 | element 1 |
| 2 | -110.65537 | 0.0069 | air |  |
| 3 | 1.55675 | 0.0759 | 1.497 / 81.54 | element 2 |
| 4 | 0.68679 | 0.3437 | air |  |
| 5 | -2.18192 | 0.0517 | 1.84661 / 23.78 | element 3 |
| 6 | 1.18063 | 0.3789 | air |  |
| 7 | -2.54861 | 0.2079 | 1.90366 / 31.32 | element 4 |
| 8 | -1.48287 | 0.0334 | air |  |
| 9 | 1.34965 | 0.1655 | 1.90366 / 31.32 | element 5 |
| 10 | infinity | 0.2248 | air |  |
| 11 | -12.28776 | 0.0517 | 1.57501 / 41.5 | element 6 |
| 12 | 1.87326 | 0.1293 | air |  |
| 13 | -1.30818 | 0.0521 | 1.84661 / 23.78 | element 7 |
| 14 | -3.45566 | 0.1034 | 1.497 / 81.54 | element 8 |
| 15 | -1.82957 | 0.0069 | air |  |
| 16 | -6.02933 | 0.1189 | 1.84661 / 23.78 | element 9 |
| 17 | -1.60481 | 0.0793 | air |  |
| 18 | infinity | 0.2299 | air | stop |
| 19 | 3.35631 | 0.0886 | 1.804 / 46.57 | element 10 |
| 20 | -7.2965 | 0.2045 | air |  |
| 21 | 9.60747 | 0.0414 | 1.62588 / 35.7 | element 11 |
| 22 | 1.10598 | 0.05 | air |  |
| 23 | 2.60843 | 0.3175 | 1.497 / 81.54 | element 12 |
| 24 | -0.61801 | 0.2045 | 1.84661 / 23.78 | element 13 |
| 25 | -1.42137 | 0.0069 | air |  |
| 26 | -13.1729 | 0.0803 | 1.57099 / 50.8 | element 14 |
| 27 | -3.29527 | 0.351 | air |  |
| 28 | infinity | 0.1672 | 1.58913 / 61.14 | element 15 |
| 29 | -1.46758 | 0.8775 | air |  |
| 30 | infinity | 0.0793 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.2757 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
