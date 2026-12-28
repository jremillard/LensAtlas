# Camera lens, 8 elements, 34.791 mm, f/1.85

- lens: US11092790B2/example-2
- source: US11092790B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.791
- f_number: 1.85
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements with spherical surfaces only. The focal length is 34.791 mm at f/1.85, with a half field of
15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.30317 | 4.66 | 1.85151 / 40.73 | element 1 |
| 2 | 56.934 | 0.19 | air |  |
| 3 | 20.46031 | 6.45 | 1.618 / 63.4 | element 2 |
| 4 | -63.24 | 1.42 | 1.57501 / 41.51 | element 3 |
| 5 | 10.21454 | 7.52 | air |  |
| 6 | infinity | 5.75 | air | stop |
| 7 | -11.17117 | 2.77 | 1.72342 / 38.02 | element 4 |
| 8 | 35.987 | 6 | 1.80401 / 46.57 | element 5 |
| 9 | -17.07431 | 0.2 | air |  |
| 10 | infinity | 4.86 | 1.83481 / 42.73 | element 6 |
| 11 | -41.60967 | 0.2 | air |  |
| 12 | 62.73342 | 5.13 | 1.497 / 81.59 | element 7 |
| 13 | -19.735 | 5.27 | 1.74001 / 28.29 | element 8 |
| 14 | -40.51807 | 10 | air |  |
| 15 | infinity | 1 | 1.5168 / 64.2 |  |
| 16 | infinity | 10.664 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.791 | mm | 0.139 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.324 | mm | 0.0853 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.0 deg | 9.2 | mm | 0.184 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
