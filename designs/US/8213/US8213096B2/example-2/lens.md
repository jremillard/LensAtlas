# Camera lens, 11 elements, 34.71 mm

- lens: US8213096B2/example-2
- source: US8213096B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.71
- f_number: 2
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 34.71 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.044 | 2.42 | 1.75519 / 27.5 | element 1 |
| 2 | 1370.158 | 0.2 | air |  |
| 3 | 26.391 | 4.47 | 1.497 / 81.6 | element 2 |
| 4 | 301.416 | 0.2 | air |  |
| 5 | 25.288 | 4.9 | 1.618 / 63.3 | element 3 |
| 6 | 56.743 | 2.35 | air |  |
| 7 | 95.884 | 5 | 1.72046 / 34.7 | element 4 |
| 8 | 10.288 | 6.88 | air |  |
| 9 | infinity | 3.93 | air | stop |
| 10 | -12.618 | 2 | 1.51633 / 64.1 | element 5 |
| 11 | 47.187 | 10.54 | 1.497 / 81.6 | element 6 |
| 12 | -17.789 | 3.25 | air |  |
| 13 | 67.659 | 2 | 1.48749 / 70.2 | element 7 |
| 14 | 31.752 | 8.62 | 1.43857 / 95 | element 8 |
| 15 | -27.667 | 0.73 | air |  |
| 16 | 29.79 | 8.88 | 1.497 / 81.6 | element 9 |
| 17 | -1942.561 | 1.58 | air |  |
| 18 | 36.22 | 10.17 | 1.497 / 81.6 | element 10 |
| 19 | -27.002 | 1.5 | 1.7495 / 35.3 | element 11 |
| 20 | 60.029 | 7 | air |  |
| 21 | infinity | 2 | 1.5168 / 64.2 |  |
| 22 | infinity | 2.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.71 | mm | 0.139 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 10.71 | mm | 0.0428 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
- Corrected on 2026-12-30: the distance behind surface 9 is 3.93, not 1. The row of the stop reads
  "9 (APERTURE -- 3.93 1.00000 STOP)": 3.93 is the distance, 1.00000 the index of air.
