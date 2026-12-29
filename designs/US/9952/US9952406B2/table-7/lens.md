# Miniature camera lens, 7 elements, 4.294 mm, f/2.295

- lens: US9952406B2/table-7
- source: US9952406B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.294
- f_number: 2.295
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 7 elements and 12 aspheric surfaces. The focal length is 4.294 mm at f/2.29.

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
| 1 | 1.957 | 0.369 | 1.544 / 56.1 | element 1, asphere |
| 2 | 3.273 | 0.1 | air | asphere |
| 3 | 2.922 | 0.395 | 1.544 / 56.1 | element 2, asphere |
| 4 | -9.89 | 0.1 | air | asphere |
| 5 | -11.571 | 0.24 | 1.639 / 23.2 | element 3, asphere |
| 6 | 4.736 | 0.204 | air | asphere |
| 7 | 3.225 | 0.301 | 1.544 / 56.1 | element 4, asphere |
| 8 | 4.458 | 0.292 | air | asphere |
| 9 | -6.636 | 0.388 | 1.544 / 56.1 | element 5, asphere |
| 10 | -2.827 | 0.091 | air |  |
| 11 | -2.549 | 0.402 | 1.639 / 23.2 | element 6, asphere |
| 12 | -2.415 | 0.255 | air |  |
| 13 | 7.668 | 0.824 | 1.534 / 55.7 | element 7, asphere |
| 14 | 1.542 | 0.238 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.609 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.329 | -2.8E-02 | -2.9E-02 | -5E-03 | -2.4E-02 | 1.4E-02 |
| 2 | 0 | -9.3E-02 | -4.2E-02 | 1.51E-01 | -1.71E-01 | 5.9E-02 |
| 3 | 0 | -3.5E-02 | -1.3E-02 | 1.96E-01 | -1.5E-01 | 2.8E-02 |
| 4 | -13.978 | -1.7E-02 | -9.7E-02 | 2.31E-01 | -1.6E-01 | 3.2E-02 |
| 5 | -38.652 | 2.4E-02 | -1.1E-01 | 2.06E-01 | -1.76E-01 | 6.6E-02 |
| 6 | 18.037 | -1.7E-02 | 3.6E-02 | -2E-02 | 4E-03 | 9E-03 |
| 7 | 0 | -1.47E-01 | 9.9E-02 | -6.8E-02 | 5.4E-02 | -2.3E-02 |
| 8 | -1.035 | -1.18E-01 | 5.5E-02 | -4.1E-02 | 4.6E-02 | -1.5E-02 |
| 9 | 5.877 | -1.1E-01 | 7.8E-02 | -4.1E-02 | 1.5E-02 | 0 |
| 11 | 0 | 2.42E-01 | -2.31E-01 | 1.15E-01 | -3.8E-02 | 5E-03 |
| 13 | -6.71 | -1.43E-01 | 1.7E-02 | 1E-03 | -1E-03 | 0 |
| 14 | -6.72 | -5.6E-02 | 1.4E-02 | -3E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.294 | mm | 0.0172 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.138 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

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
- **Doubtful value** `bf` (calculated 1.15096): the printed BFL differs from the sum of the table's
  own spaces from surface 14 to the image.
- The focus on the axis is not sharp with the printed numbers and F-number. The aspheric terms are
  printed with few digits, and rounding alone can cause this.
- Field: the text prints this height.
