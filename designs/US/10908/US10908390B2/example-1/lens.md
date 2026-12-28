# Miniature camera lens, 6 elements, 3.24 mm, f/1.45

- lens: US10908390B2/example-1
- source: US10908390B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
- f_number: 1.45
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.24 mm at f/1.45, with a half field of 41.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 2.0256 | 0.503 | 1.544 / 55.57 | element 1, asphere |
| 3 | 16.6496 | 0.02 | air | asphere |
| 4 | 2.0445 | 0.22 | 1.661 / 20.37 | element 2, asphere |
| 5 | 1.5074 | 0.412 | air | asphere |
| 6 | 8.1757 | 0.811 | 1.535 / 55.66 | element 3, asphere |
| 7 | -5.1446 | 0.205 | air | asphere |
| 8 | -1.7899 | 0.321 | 1.661 / 20.37 | element 4, asphere |
| 9 | -3.1664 | 0.03 | air | asphere |
| 10 | 1.9115 | 0.582 | 1.535 / 55.66 | element 5, asphere |
| 11 | 7.9843 | 0.382 | air | asphere |
| 12 | 1.3351 | 0.376 | 1.535 / 55.66 | element 6, asphere |
| 13 | 0.8311 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2273 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.5233217 | 8.158016E-03 | -2.680143E-02 | 5.137872E-02 | -4.552239E-02 | 1.736895E-02 | 0 | 0 |
| 3 | 0 | -1.186416E-01 | 3.764648E-01 | -5.503932E-01 | 4.653073E-01 | -2.08568E-01 | 3.84652E-02 | 0 |
| 4 | -9.411926 | -1.450062E-01 | 3.344519E-01 | -4.295233E-01 | 3.207126E-01 | -1.25063E-01 | 1.386252E-02 | 0 |
| 5 | -9.811593 | 1.394336E-01 | -3.395908E-01 | 5.684687E-01 | -5.310654E-01 | 2.485474E-01 | -4.444037E-02 | 0 |
| 6 | -41.00811 | -4.358539E-02 | -4.043112E-02 | 4.50164E-02 | -6.41014E-02 | 2.96733E-02 | 0 | 0 |
| 7 | 13.42633 | -1.250347E-01 | 8.279887E-02 | -8.327833E-02 | -1.00823E-01 | 2.374766E-01 | -1.46713E-01 | 2.998E-02 |
| 8 | 0 | 4.363393E-03 | 2.802829E-01 | -6.230058E-01 | 6.042873E-01 | -2.629289E-01 | 4.18462E-02 | -2.929831E-04 |
| 9 | -9.736357 | -1.111305E-01 | 2.236093E-01 | -2.998281E-01 | 2.238453E-01 | -8.199681E-02 | 1.14899E-02 | 4.832112E-05 |
| 10 | -2.568235 | -6.345976E-02 | 7.572655E-02 | -9.471745E-02 | 5.074949E-02 | -1.527542E-02 | 2.053298E-03 | -2.607511E-05 |
| 11 | 15.8769 | 2.918876E-02 | -6.743946E-03 | -2.43496E-02 | 9.529753E-03 | -1.417569E-03 | 6.65518E-05 | 1.434388E-07 |
| 12 | -4.473342 | -3.986822E-01 | 2.119517E-01 | -8.228684E-02 | 2.663079E-02 | -6.373961E-03 | 9.217919E-04 | -5.83551E-05 |
| 13 | -3.159869 | -2.328529E-01 | 1.607361E-01 | -7.667786E-02 | 2.299421E-02 | -4.000615E-03 | 3.645826E-04 | -1.341432E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
