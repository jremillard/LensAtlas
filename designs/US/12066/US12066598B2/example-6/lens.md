# Camera lens, 11 elements, 24.72 mm, f/1.85

- lens: US12066598B2/example-6
- source: US12066598B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.72
- f_number: 1.85
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system, lens apparatus, and image
capturing apparatus". It has 11 elements and one aspheric surface. The focal length is 24.72 mm at
f/1.85, with a half field of 41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.021 | 1.5 | 1.51633 / 64.1 | element 1 |
| 2 | 18.741 | 3.88 | air |  |
| 3 | 43.536 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 22.9 | 10.5 | air |  |
| 5 | 26.464 | 5 | 1.90043 / 37.4 | element 3 |
| 6 | -129.459 | 2.04 | air |  |
| 7 | -120.297 | 4.88 | 1.83481 / 42.7 | element 4 |
| 8 | -23.035 | 1.01 | 1.72825 / 28.5 | element 5 |
| 9 | 201.055 | 1.7 | air |  |
| 10 | infinity | 4.54 | air | stop |
| 11 | 59.005 | 1.51 | 1.804 / 46.5 | element 6 |
| 12 | 1194.251 | 3.16 | air |  |
| 13 | -19.019 | 1.05 | 1.85478 / 24.8 | element 7 |
| 14 | 38 | 6.43 | 1.58313 / 59.4 | element 8 |
| 15 | -27.217 | 0.15 | air | asphere |
| 16 | 80.132 | 5.24 | 1.91082 / 35.3 | element 9 |
| 17 | -43.861 | 1.5 | air |  |
| 18 | -117.059 | 2.41 | 1.7725 / 49.6 | element 10 |
| 19 | -49.631 | 10.5 | air |  |
| 20 | -23.346 | 1.5 | 1.51742 / 52.4 | element 11 |
| 21 | -53.345 | 11.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | 1.37287E-05 | 7.17992E-09 | 3.79205E-10 | -1.27723E-12 | -3.75238E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.72 | mm | 0.0989 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11.01 | mm | 0.044 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.2 deg | 19.54 | mm | 0.391 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
