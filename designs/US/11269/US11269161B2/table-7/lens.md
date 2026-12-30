# Miniature camera lens, 6 elements, 4.68 mm, f/1.79

- lens: US11269161B2/table-7
- source: US11269161B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.68
- f_number: 1.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system having six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.68 mm at f/1.79.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.79 (focal length divided by entrance pupil diameter).
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.764 | 0.697 | 1.546 / 56.1 | element 1, asphere |
| 2 | 5.715 | 0.115 | air | asphere |
| 3 | 6.402 | 0.218 | 1.678 / 19.2 | element 2, asphere |
| 4 | 3.504 | 0.453 | air | asphere |
| 5 | 17.896 | 0.308 | 1.620 / 25.8 | element 3, asphere |
| 6 | 24.973 | 0.431 | air | asphere |
| 7 | 3.075 | 0.265 | 1.678 / 19.2 | element 4, asphere |
| 8 | 2.596 | 0.395 | air | asphere |
| 9 | 5.640 | 0.654 | 1.546 / 56.1 | element 5, asphere |
| 10 | -2.776 | 0.631 | air | asphere |
| 11 | -2.664 | 0.36 | 1.546 / 56.1 | element 6, asphere |
| 12 | 3.654 | 0.102 | air | asphere |
| 13 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 14 | infinity | 0.658 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.043 | 1.3E-02 | 8.4E-02 | -3.16E-01 | 7.44E-01 | -1.079E+00 | 9.74E-01 | -5.33E-01 | 1.61E-01 | -2.1E-02 |
| 2 | -24.591 | -5.3E-02 | 1E-02 | 1.97E-01 | -5.67E-01 | 8.75E-01 | -8.33E-01 | 4.8E-01 | -1.53E-01 | 2E-02 |
| 3 | 21.704 | -1.32E-01 | 1.13E-01 | 1.7E-01 | -6.96E-01 | 1.211E+00 | -1.3E+00 | 8.63E-01 | -3.2E-01 | 5E-02 |
| 4 | 5.196 | -8.1E-02 | 1.17E-01 | 9E-03 | -1.89E-01 | 3.71E-01 | -5.17E-01 | 5.07E-01 | -2.79E-01 | 6.4E-02 |
| 5 | -93.852 | -9.7E-02 | 5.6E-02 | -1.49E-01 | 3.59E-01 | -9.52E-01 | 1.666E+00 | -1.656E+00 | 8.54E-01 | -1.76E-01 |
| 6 | -39.904 | -1.27E-01 | 2.17E-01 | -7.37E-01 | 1.709E+00 | -2.659E+00 | 2.645E+00 | -1.605E+00 | 5.39E-01 | -7.6E-02 |
| 7 | -26.084 | -8.5E-02 | 3.7E-02 | 3E-02 | -8.7E-02 | 8.5E-02 | -4.7E-02 | 1.6E-02 | -3E-03 | 0 |
| 8 | -21.64 | -7.1E-02 | 6E-03 | 3.5E-02 | -4.1E-02 | 2.4E-02 | -8E-03 | 2E-03 | 0 | 0 |
| 9 | -27.31 | 1.1E-02 | -1.4E-02 | -3E-03 | 6E-03 | -3E-03 | 1E-03 | 0 | 0 | 0 |
| 10 | -1.61 | 8.1E-02 | -2.8E-02 | -3E-03 | 8E-03 | -4E-03 | 1E-03 | 0 | 0 | 0 |
| 11 | -8.57 | -3.9E-02 | -1.8E-02 | 1.8E-02 | -6E-03 | 1E-03 | 0 | 0 | 0 | 0 |
| 12 | -2.106 | -7E-02 | 1.6E-02 | -2E-03 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.68 | mm | 0.0187 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 4.3 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
