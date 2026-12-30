# Miniature camera lens, 5 elements, 3.7 mm, f/2.44

- lens: US9304288B2/table-1
- source: US9304288B2
- example: TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.44
- half_field_deg: 39.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
photographing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.7 mm at
f/2.44, with a half field of 39.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 39.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -46.310 | 0.682 | 1.531 / 56.51 | element 1, asphere |
| 3 | -1.645 | 0.131 | air | asphere |
| 4 | 3.954 | 0.42 | 1.651 / 21.53 | element 2, asphere |
| 5 | 1.537 | 0.262 | air | asphere |
| 6 | 4.020 | 0.71 | 1.531 / 56.51 | element 3, asphere |
| 7 | 9.969 | 0.341 | air | asphere |
| 8 | -3.955 | 0.752 | 1.531 / 56.51 | element 4, asphere |
| 9 | -0.890 | 0.087 | air | asphere |
| 10 | 6.764 | 0.586 | 1.531 / 56.51 | element 5, asphere |
| 11 | 0.861 | 0.36 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.818 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.0253E-02 | -5.8784E-02 | 4.3072E-02 | -6.3409E-02 | 0 | 0 |
| 3 | 0 | 4.4557E-02 | -1.264E-01 | 1.1003E-01 | -5.7058E-02 | 0 | 0 |
| 4 | 0 | -4.5783E-02 | -2.1982E-02 | 3.151E-02 | -2.5065E-02 | 0 | 0 |
| 5 | 0 | -1.8153E-01 | 9.5282E-02 | -6.4564E-02 | 5.4469E-03 | 0 | 0 |
| 6 | 0 | -4.8835E-02 | 2.1646E-02 | 2.4565E-02 | -1.8138E-02 | 0 | 0 |
| 7 | 0 | -3.54E-02 | -4.2536E-02 | 0 | 0 | 0 | 0 |
| 8 | 0 | 4.962E-02 | 2.7144E-02 | -1.1151E-01 | 6.808E-02 | -2.1362E-02 | 0 |
| 9 | -3.7684 | -5.0136E-02 | 7.9252E-02 | -3.7098E-02 | 9.8133E-03 | -1.0423E-03 | 0 |
| 10 | 0 | -1.0316E-01 | 3.5685E-02 | -6.273E-03 | 5.0182E-04 | 0 | 0 |
| 11 | -5.5863 | -8.0827E-02 | 3.57E-02 | -1.0827E-02 | 2.0105E-03 | -2.0879E-04 | 9.0077E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
