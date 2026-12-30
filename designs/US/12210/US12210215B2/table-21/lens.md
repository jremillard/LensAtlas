# Miniature camera lens, 7 elements, 4.7 mm, f/1.808

- lens: US12210215B2/table-21
- source: US12210215B2
- example: Table 21, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 1.808
- half_field_deg: 39.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system including seven lenses of various refractive powers". It has 7 elements and 14 aspheric
surfaces. The focal length is 4.7 mm at f/1.808, with a half field of 39.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 1.808 (focal length divided by entrance pupil diameter).
- Half field: 39.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9548 | 0.7678 | 1.544 / 56.114 | element 1, asphere |
| 2 | 7.8859 | 0.1005 | air | asphere |
| 3 | 4.8288 | 0.2366 | 1.661 / 20.353 | element 2, asphere |
| 4 | 2.8662 | 0.4493 | air | asphere |
| 5 | 8.8655 | 0.4845 | 1.544 / 56.114 | element 3, asphere |
| 6 | 16.6746 | 0.2752 | air | asphere |
| 7 | 10.6715 | 0.3698 | 1.544 / 56.114 | element 4, asphere |
| 8 | 22.4472 | 0.2801 | air | asphere |
| 9 | -4.3816 | 0.2711 | 1.661 / 20.353 | element 5, asphere |
| 10 | -4.3828 | 0.105 | air | asphere |
| 11 | 7.9522 | 0.5677 | 1.544 / 56.114 | element 6, asphere |
| 12 | -3.0368 | 0.4648 | air | asphere |
| 13 | -7.5079 | 0.32 | 1.544 / 56.114 | element 7, asphere |
| 14 | 1.7962 | 0.1891 | air | asphere |
| 15 | infinity | 0.11 | air |  |
| 16 | infinity | 0.6749 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.8127 | 1.42E-02 | 9.2E-03 | -1.57E-02 | 2.06E-02 | -1.37E-02 | 3.7E-03 | 3E-04 | -3E-04 | 0 |
| 2 | 5.6538 | -4.72E-02 | 4.48E-02 | -3.21E-02 | 1.58E-02 | -5.9E-03 | 1E-03 | 4E-04 | -2E-04 | 0 |
| 3 | -10.668 | -8.24E-02 | 7.92E-02 | -2.66E-02 | -1.58E-02 | 2.74E-02 | -1.53E-02 | 3.9E-03 | -4E-04 | 0 |
| 4 | -0.1737 | -5.08E-02 | 3.03E-02 | 1.129E-01 | -3.063E-01 | 4.131E-01 | -3.101E-01 | 1.243E-01 | -2.05E-02 | 0 |
| 5 | 0 | -3.77E-02 | 1.56E-02 | -5.97E-02 | 7.73E-02 | -6.24E-02 | 2.68E-02 | -4.5E-03 | 3E-05 | 0 |
| 6 | 0 | -7.06E-02 | 4.82E-02 | -5.75E-02 | -9E-04 | 4.19E-02 | -3.92E-02 | 1.66E-02 | -2.8E-03 | 0 |
| 7 | 46.114 | -1.374E-01 | 4.51E-02 | 5.1E-03 | -2.98E-02 | 5.2E-03 | 7.6E-03 | -2.7E-03 | 1E-04 | 0 |
| 8 | 99 | -1.096E-01 | -4.51E-02 | 1.394E-01 | -1.519E-01 | 9.48E-02 | -3.33E-02 | 6E-03 | -4E-04 | 0 |
| 9 | -99 | -8.65E-02 | 1.152E-01 | -1.605E-01 | 1.182E-01 | -4.66E-02 | 9.9E-03 | -1.1E-03 | 5E-05 | 0 |
| 10 | -0.2245 | 5.93E-02 | -5.42E-02 | 4E-04 | 1.19E-02 | -4.4E-03 | 7E-04 | -5E-05 | 1E-06 | 0 |
| 11 | -99 | 1.031E-01 | -1.094E-01 | 5.79E-02 | -2.16E-02 | 5E-03 | -7E-04 | 4E-05 | -1E-06 | 0 |
| 12 | -4.7232 | 1.521E-01 | -1.221E-01 | 5.92E-02 | -2.02E-02 | 4.6E-03 | -7E-04 | 5E-05 | -2E-06 | 0 |
| 13 | -1.1986 | -3.23E-02 | -7.24E-02 | 5.07E-02 | -1.41E-02 | 2.1E-03 | -2E-04 | 8E-06 | -2E-07 | 0 |
| 14 | -1.2644 | -1.675E-01 | 6.62E-02 | -2.04E-02 | 4.7E-03 | -7E-04 | 8E-05 | -5E-06 | 2E-07 | -2E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.0188 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
