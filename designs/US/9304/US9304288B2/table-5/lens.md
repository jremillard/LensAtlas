# Miniature camera lens, 5 elements, 3.8 mm, f/2.35

- lens: US9304288B2/table-5
- source: US9304288B2
- example: TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.35
- half_field_deg: 38.66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
photographing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.8 mm at
f/2.35, with a half field of 38.66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.35 (focal length divided by entrance pupil diameter).
- Half field: 38.66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -60.888 | 0.701 | 1.531 / 56.51 | element 1, asphere |
| 3 | -1.684 | 0.13 | air | asphere |
| 4 | 4.105 | 0.416 | 1.632 / 23.3 | element 2, asphere |
| 5 | 1.568 | 0.268 | air | asphere |
| 6 | 4.134 | 0.723 | 1.531 / 56.51 | element 3, asphere |
| 7 | 9.835 | 0.345 | air | asphere |
| 8 | -4.126 | 0.767 | 1.531 / 56.51 | element 4, asphere |
| 9 | -0.910 | 0.091 | air | asphere |
| 10 | 7.400 | 0.596 | 1.531 / 56.51 | element 5, asphere |
| 11 | 0.875 | 0.379 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.6166E-02 | -5.3568E-02 | 3.6654E-02 | -5.0448E-02 | 0 | 0 |
| 3 | 0 | 4.1291E-02 | -1.1383E-01 | 9.47E-02 | -4.7148E-02 | 0 | 0 |
| 4 | 0 | -4.2799E-02 | -1.992E-02 | 2.6938E-02 | -2.0766E-02 | 0 | 0 |
| 5 | 0 | -1.7022E-01 | 8.5667E-02 | -5.566E-02 | 4.3484E-03 | 0 | 0 |
| 6 | 0 | -4.5791E-02 | 1.9374E-02 | 2.114E-02 | -1.4921E-02 | 0 | 0 |
| 7 | 0 | -3.3414E-02 | -3.8239E-02 | 0 | 0 | 0 | 0 |
| 8 | 0 | 4.6627E-02 | 2.4536E-02 | -9.594E-02 | 5.6186E-02 | -1.6881E-02 | 0 |
| 9 | -3.8174 | -4.6764E-02 | 7.1232E-02 | -3.1929E-02 | 8.0984E-03 | -8.2343E-04 | 0 |
| 10 | 0 | -9.6331E-02 | 3.2101E-02 | -5.3965E-03 | 4.1544E-04 | 0 | 0 |
| 11 | -5.608 | -7.4646E-02 | 3.2094E-02 | -9.3263E-03 | 1.6581E-03 | -1.6502E-04 | 6.8216E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
