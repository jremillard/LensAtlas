# Miniature camera lens, 7 elements, 6 mm, f/2.14

- lens: US11644642B2/table-5
- source: US11644642B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.14
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 6 mm at f/2.14.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.14 (focal length divided by entrance pupil diameter).
- Field: image heights up to 4.56.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.830 | 0.806 | 1.546 / 56.1 | element 1, asphere |
| 2 | 9.862 | 0.115 | air | asphere |
| 3 | 127.068 | 0.206 | 1.689 / 18.4 | element 2, asphere |
| 4 | 6.001 | 0.355 | air | asphere |
| 5 | 10.749 | 0.181 | 1.680 / 19.2 | element 3, asphere |
| 6 | 7.606 | 0.322 | air | asphere |
| 7 | infinity | 0.516 | 1.669 / 20.4 | element 4, asphere |
| 8 | -11.676 | 0.701 | air | asphere |
| 9 | 77.052 | 0.361 | 1.546 / 56.1 | element 5, asphere |
| 10 | -11.858 | 0.208 | air | asphere |
| 11 | -6.355 | 0.248 | 1.621 / 25.8 | element 6, asphere |
| 12 | -5.946 | 0.594 | air | asphere |
| 13 | -35.464 | 0.354 | 1.546 / 56.1 | element 7, asphere |
| 14 | 2.901 | 0.506 | air | asphere |
| 15 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 16 | infinity | 0.638 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.841 | 1.9E-02 | -8E-03 | 3.9E-02 | -7.2E-02 | 7.7E-02 | -4.7E-02 | 1.5E-02 | -2E-03 |
| 2 | 26.507 | -1.1E-02 | 5.5E-02 | -1.31E-01 | 1.95E-01 | -1.85E-01 | 1.07E-01 | -3.4E-02 | 4E-03 |
| 3 | 15.248 | 1.7E-02 | 7.8E-02 | -1.8E-01 | 2.88E-01 | -2.92E-01 | 1.84E-01 | -6.3E-02 | 9E-03 |
| 4 | 6.857 | 1.9E-02 | 2.2E-02 | 6.4E-02 | -2.27E-01 | 3.78E-01 | -3.32E-01 | 1.56E-01 | -3E-02 |
| 5 | 0 | -1.23E-01 | 8.7E-02 | -5.6E-02 | 1.7E-01 | -2.93E-01 | 2.66E-01 | -1.24E-01 | 2.3E-02 |
| 6 | 0 | -1.31E-01 | 1.41E-01 | -1.74E-01 | 3.62E-01 | -4.67E-01 | 3.53E-01 | -1.46E-01 | 2.5E-02 |
| 7 | -95.502 | -6.4E-02 | 1.3E-02 | 1.4E-02 | 6E-03 | -2.4E-02 | 2.1E-02 | -8E-03 | 1E-03 |
| 8 | -1.463 | -5.4E-02 | 1E-03 | 2E-02 | -3.7E-02 | 4.2E-02 | -2.6E-02 | 9E-03 | -1E-03 |
| 9 | 83.726 | -5.4E-02 | 4.3E-02 | -7.2E-02 | 5E-02 | -1.8E-02 | 2E-03 | 0 | 0 |
| 10 | 19.055 | -8.1E-02 | 1.64E-01 | -2.18E-01 | 1.54E-01 | -6.4E-02 | 1.6E-02 | -2E-03 | 0 |
| 11 | 6.205 | -3.9E-02 | 1.15E-01 | -1.68E-01 | 1.12E-01 | -4.3E-02 | 1.1E-02 | -2E-03 | 0 |
| 12 | 3.301 | 3.5E-02 | -9E-03 | -2.7E-02 | 2.2E-02 | -8E-03 | 1E-03 | 0 | 0 |
| 13 | 35.076 | -1.09E-01 | 3.1E-02 | -5E-03 | 1E-03 | 0 | 0 | 0 | 0 |
| 14 | -0.12 | -1.49E-01 | 6.4E-02 | -2.6E-02 | 8E-03 | -2E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 2 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- The aspheric terms are printed with three decimals only. For the high powers that is too coarse
  near the edge, so rays through the outer part of the aperture and field do not meet.
