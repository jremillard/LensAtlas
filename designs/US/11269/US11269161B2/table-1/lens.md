# Miniature camera lens, 6 elements, 4.03 mm, f/2.07

- lens: US11269161B2/table-1
- source: US11269161B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2.07
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system having six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.03 mm at f/2.07.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.07 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.55.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.547 | 0.528 | 1.546 / 56.1 | element 1, asphere |
| 2 | 4.444 | 0.063 | air | asphere |
| 3 | 4.715 | 0.205 | 1.667 / 20.4 | element 2, asphere |
| 4 | 2.644 | 0.262 | air | asphere |
| 5 | 4.148 | 0.274 | 1.546 / 56.1 | element 3, asphere |
| 6 | 5.577 | 0.413 | air | asphere |
| 7 | 2.458 | 0.238 | 1.645 / 23.5 | element 4, asphere |
| 8 | 2.258 | 0.413 | air | asphere |
| 9 | 7.388 | 0.447 | 1.546 / 56.1 | element 5, asphere |
| 10 | -2.059 | 0.515 | air | asphere |
| 11 | -2.367 | 0.34 | 1.546 / 56.1 | element 6, asphere |
| 12 | 2.972 | 0.1 | air | asphere |
| 13 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 14 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.582 | 7.5E-02 | -2.58E-01 | 1.253E+00 | -3.508E+00 | 5.855E+00 | -5.834E+00 | 3.178E+00 | -7.31E-01 |
| 2 | -25.457 | -1.77E-01 | 7.16E-01 | -2.193E+00 | 4.628E+00 | -6.854E+00 | 6.735E+00 | -3.852E+00 | 9.45E-01 |
| 3 | 19.937 | -2.76E-01 | 1.024E+00 | -2.96E+00 | 6.522E+00 | -1.0604E+01 | 1.1802E+01 | -7.686E+00 | 2.129E+00 |
| 4 | 4.678 | -8.9E-02 | -1.38E-01 | 3.346E+00 | -1.5924E+01 | 3.98E+01 | -5.6408E+01 | 4.3028E+01 | -1.3739E+01 |
| 5 | 1.565 | -1.31E-01 | -1.75E-01 | 2.173E+00 | -9.751E+00 | 2.2839E+01 | -3.0105E+01 | 2.1166E+01 | -6.119E+00 |
| 6 | 7.803 | -1.22E-01 | -2.49E-01 | 2.091E+00 | -7.33E+00 | 1.3726E+01 | -1.4532E+01 | 8.203E+00 | -1.901E+00 |
| 7 | -22.475 | -1.49E-01 | 2.3E-01 | -5.39E-01 | 8.89E-01 | -9.17E-01 | 5.32E-01 | -1.6E-01 | 2E-02 |
| 8 | -16.657 | -1.8E-01 | 2.56E-01 | -5.31E-01 | 7.72E-01 | -6.9E-01 | 3.56E-01 | -9.6E-02 | 1.1E-02 |
| 9 | -73.586 | 3.5E-02 | -5.7E-02 | 8E-03 | 1.4E-02 | -1.4E-02 | 6E-03 | -1E-03 | 0 |
| 10 | -1.936 | 1.45E-01 | -1.22E-01 | 7.1E-02 | -2.8E-02 | 7E-03 | -1E-03 | 0 | 0 |
| 11 | -6.753 | -6.7E-02 | -7.6E-02 | 1.02E-01 | -4.6E-02 | 1.1E-02 | -2E-03 | 0 | 0 |
| 12 | -4.259 | -1.4E-01 | 6.2E-02 | -2.1E-02 | 6E-03 | -1E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
