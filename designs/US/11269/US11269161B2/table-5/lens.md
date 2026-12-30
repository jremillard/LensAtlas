# Miniature camera lens, 6 elements, 4.697 mm, f/1.82

- lens: US11269161B2/table-5
- source: US11269161B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.697
- f_number: 1.82
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system having six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.697 mm at f/1.82.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.82 (focal length divided by entrance pupil diameter).
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.800 | 0.737 | 1.546 / 56.1 | element 1, asphere |
| 2 | 6.120 | 0.1 | air | asphere |
| 3 | 6.526 | 0.259 | 1.680 / 19.2 | element 2, asphere |
| 4 | 3.411 | 0.392 | air | asphere |
| 5 | 7.959 | 0.294 | 1.546 / 56.1 | element 3, asphere |
| 6 | 9.272 | 0.494 | air | asphere |
| 7 | 3.230 | 0.319 | 1.621 / 25.8 | element 4, asphere |
| 8 | 2.452 | 0.331 | air | asphere |
| 9 | 3.889 | 0.621 | 1.546 / 56.1 | element 5, asphere |
| 10 | -3.078 | 0.622 | air | asphere |
| 11 | -2.408 | 0.36 | 1.546 / 56.1 | element 6, asphere |
| 12 | 4.481 | 0.528 | air | asphere |
| 13 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 14 | infinity | 0.231 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.359 | 2.5E-02 | 1.1E-02 | -1.8E-02 | 2.6E-02 | -2.9E-02 | 2E-02 | -8E-03 | 1E-03 |
| 2 | -45.775 | -8.3E-02 | 1.35E-01 | -1.96E-01 | 2.56E-01 | -2.52E-01 | 1.57E-01 | -5.5E-02 | 8E-03 |
| 3 | 22.884 | -1.63E-01 | 2.49E-01 | -2.41E-01 | 2.27E-01 | -2.22E-01 | 1.72E-01 | -7.7E-02 | 1.4E-02 |
| 4 | 5.025 | -1.04E-01 | 2.23E-01 | -3.16E-01 | 4.78E-01 | -5.76E-01 | 4.51E-01 | -1.93E-01 | 3.6E-02 |
| 5 | -99 | -9.1E-02 | -2.9E-02 | 2.7E-01 | -9.04E-01 | 1.504E+00 | -1.384E+00 | 6.64E-01 | -1.27E-01 |
| 6 | -9.479 | -1.12E-01 | 3E-02 | 9.9E-02 | -4.04E-01 | 6.16E-01 | -4.91E-01 | 2.02E-01 | -3.3E-02 |
| 7 | -27.514 | -9.3E-02 | 9.1E-02 | -9.7E-02 | 8E-02 | -4.5E-02 | 1.5E-02 | -3E-03 | 0 |
| 8 | -21.909 | -7.6E-02 | 1.9E-02 | -7E-03 | 6E-03 | -5E-03 | 2E-03 | 0 | 0 |
| 9 | -25.621 | 1.9E-02 | -1.8E-02 | 4E-03 | 1E-03 | -2E-03 | 1E-03 | 0 | 0 |
| 10 | -1.483 | 7.4E-02 | -3.1E-02 | 2E-02 | -1.2E-02 | 4E-03 | -1E-03 | 0 | 0 |
| 11 | -7.623 | -6.5E-02 | 1E-03 | 1.1E-02 | -4E-03 | 1E-03 | 0 | 0 | 0 |
| 12 | -1.44 | -7.1E-02 | 1.9E-02 | -4E-03 | 1E-03 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.697 | mm | 0.0188 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 2.7 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
