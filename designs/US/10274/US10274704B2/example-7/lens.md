# Camera lens, 13 elements, 114.5 mm, f/2.07

- lens: US10274704B2/example-7
- source: US10274704B2
- example: Example 7, TABLE-US-00019 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 114.5
- f_number: 2.07
- half_field_deg: 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements with spherical surfaces only. The focal length is 114.5 mm at f/2.07, with a half field
of 13.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.6453 | 6.0955 | 1.94 / 28.45 | element 1 |
| 2 | 650.9586 | 0.4826 | air |  |
| 3 | 62.2091 | 7.7235 | 1.497 / 81.61 | element 2 |
| 4 | 161.7608 | 2.4154 | air |  |
| 5 | 1867.0558 | 1.9316 | 1.69654 / 30.25 | element 3 |
| 6 | 47.5915 | 4.3474 | air |  |
| 7 | 75.9174 | 3.8636 | 1.497 / 81.61 | element 4 |
| 8 | 160.1419 | 12.0754 | air |  |
| 9 | 95.0491 | 1.6043 | 1.57116 / 41.66 | element 5 |
| 10 | 31.1001 | 12.569 | 1.618 / 63.33 | element 6 |
| 11 | -240.9588 | 5.3126 | air |  |
| 12 | infinity | 6.762 | air | stop |
| 13 | -116.0939 | 3.139 | 1.95906 / 17.47 | element 7 |
| 14 | -54.272 | 1.4586 | 1.70197 / 35.65 | element 8 |
| 15 | 48.4916 | 6.2791 | air |  |
| 16 | -118.0709 | 3.8644 | 1.497 / 81.61 | element 9 |
| 17 | -62.1677 | 19.908 | air |  |
| 18 | 83.789 | 8.694 | 1.79065 / 48.94 | element 10 |
| 19 | -50.9544 | 3.8744 | 1.72177 / 28.91 | element 11 |
| 20 | -161.0091 | 0.0479 | air |  |
| 21 | -199.5179 | 7.2454 | 1.90486 / 37.51 | element 12 |
| 22 | -81.9311 | 7.8732 | air |  |
| 23 | -58.8558 | 1.9799 | 1.55999 / 43.75 | element 13 |
| 24 | 133.3033 | 28.8163 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.0189 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 114.5 | mm | 0.458 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 31.94 | mm | 0.128 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
