# Camera lens, 11 elements, 50 mm

- lens: US8213096B2/example-7
- source: US8213096B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 2.83
- half_field_deg: 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 50 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.055 | 2.82 | 1.74949 / 35.3 | element 1 |
| 2 | 125.846 | 0.2 | air |  |
| 3 | 18.617 | 4.49 | 1.43875 / 95 | element 2 |
| 4 | -930.122 | 0.59 | air |  |
| 5 | 35.289 | 2.33 | 1.58913 / 61.1 | element 3 |
| 6 | 45.773 | 2.61 | air |  |
| 7 | -279.675 | 5 | 1.72046 / 34.7 | element 4 |
| 8 | 10.869 | 4.98 | air |  |
| 9 | infinity | 5.33 | air | stop |
| 10 | -14.762 | 2 | 1.48749 / 70.2 | element 5 |
| 11 | 14.547 | 8.3 | 1.497 / 81.6 | element 6 |
| 12 | -22.939 | 5.17 | air |  |
| 13 | 53.232 | 2 | 1.48749 / 70.2 | element 7 |
| 14 | 30.445 | 6.29 | 1.43875 / 95 | element 8 |
| 15 | -35.46 | 1 | air |  |
| 16 | 90 | 6.06 | 1.497 / 81.6 | element 9 |
| 17 | -44.216 | 6.95 | air |  |
| 18 | 53.978 | 5.6 | 1.497 / 81.6 | element 10 |
| 19 | -16.502 | 1.5 | 1.603 / 65.4 | element 11 |
| 20 | 66.412 | 5 | air |  |
| 21 | infinity | 1 | 1.5168 / 64.2 |  |
| 22 | infinity | 11.79 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 17.45 | mm | 0.0698 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
- Corrected on 2026-12-30: the distance behind surface 9 is 5.33, not 1. The row of the stop reads
  "9 (APERTURE -- 5.33 1.00000 STOP)": 5.33 is the distance, 1.00000 the index of air.
