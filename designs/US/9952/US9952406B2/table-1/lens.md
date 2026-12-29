# Miniature camera lens, 7 elements, 4.547 mm, f/2.355

- lens: US9952406B2/table-1
- source: US9952406B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.547
- f_number: 2.355
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.547 mm at f/2.35.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.428.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.95 | 0.37 | 1.544 / 56.1 | element 1, asphere |
| 2 | 2.711 | 0.08 | air | asphere |
| 3 | 2.478 | 0.514 | 1.544 / 56.1 | element 2, asphere |
| 4 | -7.494 | 0.1 | air | asphere |
| 5 | -8.354 | 0.24 | 1.639 / 23.2 | element 3, asphere |
| 6 | 4.731 | 0.213 | air | asphere |
| 7 | 4.292 | 0.317 | 1.639 / 23.2 | element 4, asphere |
| 8 | 4.034 | 0.121 | air | asphere |
| 9 | -35.733 | 0.467 | 1.544 / 56.1 | element 5, asphere |
| 10 | -3.222 | 0.259 | air | asphere |
| 11 | -2.446 | 0.352 | 1.639 / 23.2 | element 6, asphere |
| 12 | -2.118 | 0.401 | air | asphere |
| 13 | -9.809 | 0.763 | 1.534 / 55.7 | element 7, asphere |
| 14 | 2.087 | 0.154 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.6069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.848 | -2.4E-02 | -2.1E-02 | 6E-03 | -2.2E-02 | 9E-03 |
| 2 | 0 | -7.2E-02 | -3.7E-02 | 1.58E-01 | -1.7E-01 | 5.3E-02 |
| 3 | 0 | -2.7E-02 | -2.4E-02 | 1.83E-01 | -1.52E-01 | 4.1E-02 |
| 4 | -51.016 | -1.8E-02 | -8.3E-02 | 2.06E-01 | -1.47E-01 | 3.6E-02 |
| 5 | -38.78 | 3.5E-02 | -9.7E-02 | 2.22E-01 | -1.98E-01 | 6.4E-02 |
| 6 | 17.336 | -1.3E-02 | 4.6E-02 | -2.5E-02 | 1.8E-02 | -5E-03 |
| 7 | 0 | -1.8E-01 | 1.51E-01 | -1.63E-01 | 1.31E-01 | -4E-02 |
| 8 | -27.496 | -1.43E-01 | 1.3E-01 | -1.19E-01 | 7.7E-02 | -1.7E-02 |
| 9 | 0 | -1.03E-01 | 1.07E-01 | -6.1E-02 | 2.1E-02 | -1E-03 |
| 10 | 0 | 0 | 1.07E-01 | -8.2E-02 | 1.1E-02 | -1E-03 |
| 11 | 0 | 1.23E-01 | -1.36E-01 | 5.7E-02 | -2.2E-02 | 4E-03 |
| 12 | -0.194 | 1.21E-01 | -9.9E-02 | 3.8E-02 | -1.1E-02 | 2E-03 |
| 13 | -62.71 | -1.36E-01 | 2.4E-02 | -2E-03 | -2E-03 | 0 |
| 14 | -10.695 | -5.3E-02 | 1.4E-02 | -3E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5474 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.0537 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, conic
  constants, aspheric terms.
- Coefficients are printed to only 3 decimals (coarse). Table 11 calls IMH 3.428 mm the sensor
  diagonal, but with f about 4.4 mm it is probably the half diagonal, so no image height is taken.
- **Doubtful value** `bf` (calculated 1.06026): the printed BFL differs from the sum of the table's
  own spaces from surface 14 to the image.
- Field: the text prints this height.
