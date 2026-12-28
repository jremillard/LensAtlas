# Camera lens, 19 elements, 71.4 mm, f/2.9

- lens: US8405906B2/table-5
- source: US8405906B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.4
- f_number: 2.9
- half_field_deg: 17.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for manufacturing zoom lens system". It has 19 elements with spherical surfaces only. The focal
length is 71.4 mm at f/2.9, with a half field of 17.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.06 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 213.2625 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 83.9093 | 10 | 1.49782 / 82.52 | element 2 |
| 3 | 1658.5174 | 0.1 | air |  |
| 4 | 104.1537 | 8.5 | 1.49782 / 82.52 | element 3 |
| 5 | -20142.024 | 0.1 | air |  |
| 6 | 84.2773 | 7.5 | 1.603001 / 65.46 | element 4 |
| 7 | 817.7984 | 2 | air |  |
| 8 | 313.9238 | 2.2 | 1.834807 / 42.72 | element 5 |
| 9 | 33.5757 | 7.661 | air |  |
| 10 | -75.7612 | 2 | 1.48749 / 70.41 | element 6 |
| 11 | 40.6855 | 6 | 1.84666 / 23.78 | element 7 |
| 12 | 390.5792 | 4.407 | air |  |
| 13 | -46.5395 | 2.2 | 1.62299 / 58.22 | element 8 |
| 14 | -158.044 | 31.317 | air |  |
| 15 | -2307.6586 | 4.5 | 1.76684 / 46.8 | element 9 |
| 16 | -104.6037 | 0.1 | air |  |
| 17 | 151.1718 | 7.5 | 1.49782 / 82.52 | element 10 |
| 18 | -57.3586 | 2 | 1.834 / 37.16 | element 11 |
| 19 | -129.0561 | 21.434 | air |  |
| 20 | infinity | 1 | air | stop |
| 21 | 60 | 2 | 1.72825 / 28.46 | element 12 |
| 22 | 28.8113 | 9 | 1.71995 / 50.23 | element 13 |
| 23 | 233.9935 | 29.871 | air |  |
| 24 | -1052.9199 | 5 | 1.84666 / 23.78 | element 14 |
| 25 | -31.3846 | 2 | 1.800999 / 34.96 | element 15 |
| 26 | 57.3306 | 5.246 | air |  |
| 27 | 154.0318 | 2 | 1.834807 / 42.72 | element 16 |
| 28 | 43.026 | 8 | 1.49782 / 82.52 | element 17 |
| 29 | -84.8918 | 0.1 | air |  |
| 30 | 41.1435 | 8 | 1.49782 / 82.52 | element 18 |
| 31 | -345.8327 | 10 | air |  |
| 32 | -46.4776 | 2 | 1.79952 / 42.24 | element 19 |
| 33 | -74.9722 | 53.464932 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.286 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 53.445 | mm | 0.214 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.06 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
