# Camera lens, 11 elements, 24.72 mm, f/1.85

- lens: US11714260B2/example-3
- source: US11714260B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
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

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, and image
pickup apparatus". It has 11 elements and one aspheric surface. The focal length is 24.72 mm at
f/1.85, with a half field of 41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 352.223 | 1.57 | 1.51633 / 64.1 | element 1 |
| 2 | 16.734 | 15.32 | air |  |
| 3 | 32.834 | 3.88 | 1.91082 / 35.3 | element 2 |
| 4 | -101.361 | 2.45 | air |  |
| 5 | -173.026 | 3.85 | 1.90043 / 37.4 | element 3 |
| 6 | -20.106 | 1 | 1.72825 / 28.5 | element 4 |
| 7 | 92.116 | 2.92 | air |  |
| 8 | infinity | 3.4 | air | stop |
| 9 | 70.143 | 1.65 | 1.6779 / 55.3 | element 5 |
| 10 | -252.397 | 3.51 | air |  |
| 11 | -15.958 | 1 | 1.85478 / 24.8 | element 6 |
| 12 | 71.9 | 3.99 | 1.497 / 81.5 | element 7 |
| 13 | -28.609 | 0.15 | air |  |
| 14 | 162.276 | 5.15 | 1.91082 / 35.3 | element 8 |
| 15 | -27.659 | 0.15 | air |  |
| 16 | -83.02 | 2.5 | 1.5311 / 55.9 | element 9 |
| 17 | -48.642 | 2.56 | air | asphere |
| 18 | -79.703 | 2.09 | 1.72916 / 54.7 | element 10 |
| 19 | -45.71 | 10.3 | air |  |
| 20 | -24.031 | 2.55 | 1.51742 / 52.4 | element 11 |
| 21 | -44.953 | 11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | 1.70126E-05 | -2.50325E-09 | 1.03885E-10 | -5.41918E-13 | 1.15952E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.72 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.2 deg | 19.34 | mm | 0.387 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
