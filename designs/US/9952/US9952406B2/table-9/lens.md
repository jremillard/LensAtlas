# Miniature camera lens, 7 elements, 4.4 mm, f/2.256

- lens: US9952406B2/table-9
- source: US9952406B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 2.256
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 7 elements and 13 aspheric surfaces. The focal length is 4.4 mm at f/2.26.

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
| 1 | 1.931 | 0.367 | 1.544 / 56.1 | element 1, asphere |
| 2 | 2.993 | 0.103 | air | asphere |
| 3 | 2.75 | 0.411 | 1.544 / 56.1 | element 2, asphere |
| 4 | -11.262 | 0.1 | air | asphere |
| 5 | -13.547 | 0.24 | 1.639 / 23.2 | element 3, asphere |
| 6 | 4.743 | 0.219 | air | asphere |
| 7 | 3.212 | 0.285 | 1.544 / 56.1 | element 4, asphere |
| 8 | 4.233 | 0.33 | air | asphere |
| 9 | -6.818 | 0.371 | 1.544 / 56.1 | element 5, asphere |
| 10 | -2.855 | 0.138 | air |  |
| 11 | -2.675 | 0.428 | 1.639 / 23.2 | element 6, asphere |
| 12 | -2.329 | 0.323 | air | asphere |
| 13 | 14.684 | 0.674 | 1.534 / 55.7 | element 7, asphere |
| 14 | 1.55 | 0.213 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.318 | -2.7E-02 | -3.3E-02 | 5E-03 | -3.4E-02 | 1.8E-02 |
| 2 | 0 | -9.4E-02 | -5.2E-02 | 1.66E-01 | -1.86E-01 | 6.4E-02 |
| 3 | 0 | -3.4E-02 | -2E-02 | 2.02E-01 | -1.53E-01 | 3E-02 |
| 4 | -24.417 | -1.7E-02 | -1.06E-01 | 2.54E-01 | -1.79E-01 | 3.8E-02 |
| 5 | -38.652 | 2.3E-02 | -1.15E-01 | 2.11E-01 | -1.75E-01 | 6.5E-02 |
| 6 | 18.097 | -1.2E-02 | 3.5E-02 | -3E-02 | 1.2E-02 | 1E-02 |
| 7 | 0 | -1.57E-01 | 1.28E-01 | -1E-01 | 6.8E-02 | -2.4E-02 |
| 8 | -3.129 | -1.41E-01 | 9.9E-02 | -8.2E-02 | 6.5E-02 | -1.9E-02 |
| 9 | 13.482 | -1.22E-01 | 1.01E-01 | -6.8E-02 | 2.9E-02 | -3E-03 |
| 11 | 0 | 2.36E-01 | -2.55E-01 | 1.39E-01 | -4.9E-02 | 7E-03 |
| 12 | 0.598 | 2.2E-01 | -1.97E-01 | 9.6E-02 | -2.8E-02 | 3E-03 |
| 13 | -62.71 | -1.32E-01 | 8E-03 | 3E-03 | -1E-03 | 0 |
| 14 | -7.444 | -5.9E-02 | 1.5E-02 | -3E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.113 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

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
- **Doubtful value** `bf` (calculated 1.124): the printed BFL differs from the sum of the table's
  own spaces from surface 14 to the image.
- Field: the text prints this height.
