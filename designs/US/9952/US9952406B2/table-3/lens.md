# Miniature camera lens, 7 elements, 4.574 mm, f/2.355

- lens: US9952406B2/table-3
- source: US9952406B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.574
- f_number: 2.355
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.574 mm at f/2.35.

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
| 1 | 1.95 | 0.378 | 1.544 / 56.1 | element 1, asphere |
| 2 | 3.284 | 0.1 | air | asphere |
| 3 | 2.921 | 0.4 | 1.544 / 56.1 | element 2, asphere |
| 4 | -8.375 | 0.1 | air | asphere |
| 5 | -9.516 | 0.22 | 1.639 / 23.2 | element 3, asphere |
| 6 | 4.647 | 0.254 | air | asphere |
| 7 | 4.611 | 0.35 | 1.639 / 23.2 | element 4, asphere |
| 8 | 4.472 | 0.141 | air | asphere |
| 9 | -38.36 | 0.367 | 1.544 / 56.1 | element 5, asphere |
| 10 | -3.349 | 0.381 | air | asphere |
| 11 | -1.934 | 0.311 | 1.639 / 23.2 | element 6, asphere |
| 12 | -1.766 | 0.272 | air | asphere |
| 13 | -13.212 | 0.902 | 1.534 / 55.7 | element 7, asphere |
| 14 | 2.062 | 0.176 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.605 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.02 | -2.7E-02 | -2.5E-02 | 2E-03 | -1.6E-02 | 9E-03 |
| 2 | 0 | -8.1E-02 | -3.5E-02 | 1.58E-01 | -1.61E-01 | 5.1E-02 |
| 3 | 0 | -2.6E-02 | -2.3E-02 | 2.03E-01 | -1.66E-01 | 3.7E-02 |
| 4 | -30.147 | 4E-03 | -1.14E-01 | 2.46E-01 | -1.95E-01 | 5.4E-02 |
| 5 | -38.78 | 3.6E-02 | -1E-01 | 2.29E-01 | -2.08E-01 | 7.7E-02 |
| 6 | 17.506 | -2.4E-02 | 1.07E-01 | -1.3E-02 | 1.6E-02 | -4E-03 |
| 7 | 0 | -1.52E-01 | 1.14E-01 | -1.22E-01 | -1.07E-01 | -3.8E-02 |
| 8 | -24.728 | -1.24E-01 | 1.05E-01 | -1.07E-01 | 7.9E-02 | -1.9E-02 |
| 9 | 0 | -8.1E-02 | 7.4E-02 | -6.4E-02 | 3.5E-02 | -5E-03 |
| 10 | 0 | -1.07E-01 | -1.66E-01 | -1.07E-01 | 2.29E-01 | 0 |
| 11 | 0 | 1.4E-01 | -1.42E-01 | 5.3E-02 | -1.5E-02 | 1E-03 |
| 12 | -0.226 | 1.39E-01 | -1.12E-01 | 4.3E-02 | -1.1E-02 | 1E-03 |
| 13 | -62.71 | -1.2E-01 | 1.7E-02 | -1E-03 | -1E-03 | 0 |
| 14 | -10.695 | -4.2E-02 | 1E-02 | -2E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.574 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.076 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, conic
  constants, aspheric terms.
- Coefficients are printed to only 3 decimals (coarse). Table 11 calls IMH 3.428 mm the sensor
  diagonal, but with f about 4.4 mm it is probably the half diagonal, so no image height is taken.
  The 6th order coefficient of surface 6 is printed as -0.107 and read as +0.107 (misprint: the
  axial image only comes out sharp with the positive sign).
- Field: the text prints this height.
