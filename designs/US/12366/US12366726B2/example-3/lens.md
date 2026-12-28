# Camera lens, 16 elements, 24.48 mm, f/1.44

- lens: US12366726B2/example-3
- source: US12366726B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.48
- f_number: 1.44
- half_field_deg: 41.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 16 elements and 2 aspheric surfaces. The focal length is 24.48 mm at
f/1.44, with a half field of 41.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.478 | 1.2 | 1.48749 / 70.2 | element 1 |
| 2 | 21.266 | 11.48 | air |  |
| 3 | -29.64 | 1 | 1.497 / 81.5 | element 2 |
| 4 | 49.198 | 3.48 | air |  |
| 5 | 94.394 | 10.37 | 1.91082 / 35.3 | element 3 |
| 6 | -22.678 | 1.2 | 1.85478 / 24.8 | element 4 |
| 7 | -65.536 | 1 | air |  |
| 8 | -3505.263 | 2.73 | 1.59282 / 68.6 | element 5 |
| 9 | -110.997 | 4.9 | air |  |
| 10 | 41.287 | 4.41 | 1.59282 / 68.6 | element 6 |
| 11 | 3116.861 | 1.29 | air |  |
| 12 | 140.24 | 6.13 | 1.804 / 46.6 | element 7 |
| 13 | -34.574 | 1 | 1.5666 / 19.1 | element 8 |
| 14 | -27.319 | 0.99 | 1.59551 / 39.2 | element 9 |
| 15 | 61.895 | 3.3 | air |  |
| 16 | infinity | 6.65 | air | stop |
| 17 | -33.899 | 5.61 | 1.59522 / 67.7 | element 10 |
| 18 | -15.08 | 0.9 | 1.68893 / 31.1 | element 11 |
| 19 | -1688.609 | 0.15 | air |  |
| 20 | 35.766 | 9.47 | 1.59282 / 68.6 | element 12 |
| 21 | -33.311 | 0.15 | air |  |
| 22 | 140.088 | 3.9 | 1.854 / 40.4 | element 13, asphere |
| 23 | -70.411 | 1 | air | asphere |
| 24 | 87.268 | 1 | 1.6134 / 44.3 | element 14 |
| 25 | 26.907 | 6.4 | air |  |
| 26 | -64.818 | 1 | 1.85478 / 24.8 | element 15 |
| 27 | 746.64 | 0.22 | air |  |
| 28 | 61.048 | 4.14 | 1.92286 / 20.9 | element 16 |
| 29 | -4739.779 | 13.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | -2.75324E-05 | -4.86143E-08 | -1.73828E-10 | 9.21692E-13 |
| 23 | 0 | -1.02537E-05 | -4.09503E-08 | -3.61973E-11 | 5.72179E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.48 | mm | 0.0979 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.46 | mm | 0.0538 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
