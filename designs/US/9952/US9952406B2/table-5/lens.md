# Miniature camera lens, 7 elements, 4.386 mm, f/2.307

- lens: US9952406B2/table-5
- source: US9952406B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.386
- f_number: 2.307
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 7 elements and 13 aspheric surfaces. The focal length is 4.386 mm at f/2.31.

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
| 1 | 2.186 | 0.368 | 1.544 / 56.1 | element 1, asphere |
| 2 | 4.26 | 0.1 | air | asphere |
| 3 | 2.946 | 0.423 | 1.544 / 56.1 | element 2, asphere |
| 4 | -5.824 | 0.1 | air | asphere |
| 5 | -6.306 | 0.24 | 1.639 / 23.2 | element 3, asphere |
| 6 | 4.638 | 0.3 | air | asphere |
| 7 | 13.116 | 0.318 | 1.639 / 23.2 | element 4, asphere |
| 8 | -83.608 | 0.102 | air | asphere |
| 9 | -4.616 | 0.3 | 1.544 / 56.1 | element 5, asphere |
| 10 | -4.751 | 0.112 | air | asphere |
| 11 | -3.645 | 0.537 | 1.544 / 56.1 | element 6, asphere |
| 12 | -1.619 | 0.691 | air | asphere |
| 13 | -5.209 | 0.493 | 1.534 / 55.7 | element 7 |
| 14 | 2.039 | 0.166 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.614 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.133 | -3.5E-02 | -1.6E-02 | -1E-02 | 8E-03 | -2E-03 |
| 2 | 0 | -9.2E-02 | 3.9E-02 | 2.6E-02 | -2.1E-02 | -1E-03 |
| 3 | 0 | -3.8E-02 | 3.9E-02 | 7E-02 | -6.5E-02 | 1.5E-02 |
| 4 | -8 | -1E-03 | -7.3E-02 | 1.08E-01 | -6.8E-02 | 1.9E-02 |
| 5 | -38.78 | 3.5E-02 | -5.5E-02 | 1.24E-01 | -1.14E-01 | 4E-02 |
| 6 | 16.697 | -4E-03 | 2.9E-02 | 2.3E-02 | -9E-03 | -8E-03 |
| 7 | 0 | -1.66E-01 | 1.8E-02 | -7E-03 | 1.09E-01 | -6E-02 |
| 8 | -9.207 | -1.33E-01 | 3E-02 | -2E-02 | 4.2E-02 | -1.3E-02 |
| 9 | -1.83 | -3.9E-02 | 9.5E-02 | -1.08E-01 | 4.5E-02 | -3E-03 |
| 10 | 0 | 1.2E-02 | 3.2E-02 | 3.5E-02 | -1.4E-02 | 0 |
| 11 | 0 | 7.4E-02 | -8.9E-02 | 7.3E-02 | -2.8E-02 | 2E-03 |
| 12 | -2.667 | 5.5E-02 | -3.7E-02 | 3.2E-02 | -1.4E-02 | 2E-03 |
| 14 | -10.694 | -4.9E-02 | 1.2E-02 | -2E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3862 | mm | 0.0175 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.066 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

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
  Table 6 repeats the whole column of surface 12 (radius -1.619 and coefficients) for surface 13, so
  the aspheric form of surface 13 is not printed and it is left spherical.
- **Doubtful value** `bf` (calculated 1.08164): the printed BFL differs from the sum of the table's
  own spaces from surface 14 to the image.
- The focus on the axis is not sharp with the printed numbers and F-number. The aspheric terms are
  printed with few digits, and rounding alone can cause this.
- Field: the text prints this height.
