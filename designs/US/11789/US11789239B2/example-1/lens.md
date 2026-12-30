# Miniature camera lens, 7 elements

- lens: US11789239B2/example-1
- source: US11789239B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 13 aspheric surfaces. The patent prints no focal length; the table gives 4.904 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0605 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0536 | 0.9035 | 1.546 / 56.114 | element 1, asphere |
| 2 | 8.699 | 0.121 | air | , asphere |
| 3 | 5.7984 | 0.23 | 1.669 / 20.353 | element 2 |
| 4 | 3.2822 | 0.372 | air | asphere |
| 5 | 18.2423 | 0.502 | 1.546 / 56.114 | element 3, asphere |
| 6 | -30.8318 | 0.1292 | air | asphere |
| 7 | 9.4556 | 0.26 | 1.669 / 20.353 | element 4, asphere |
| 8 | 6.8529 | 0.2842 | air | asphere |
| 9 | 114.7177 | 0.3399 | 1.669 / 20.353 | element 5, asphere |
| 10 | 7.7503 | 0.2357 | air | asphere |
| 11 | 3.8296 | 0.8015 | 1.546 / 56.114 | element 6, asphere |
| 12 | -2.3157 | 0.5095 | air | asphere |
| 13 | -2.7231 | 0.38 | 1.546 / 56.114 | element 7, asphere |
| 14 | 2.7638 | 0.1236 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.197 |  |
| 16 | infinity | 0.686 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.0628 | 1.39E-02 | 9.4E-03 | -1.41E-02 | 1.68E-02 | -1.21E-02 | 5E-03 |
| 2 | -0.0012 | 1E-04 | 4.32E-02 | -2.68E-02 | 1.08E-02 | -4.2E-03 | 1.5E-03 |
| 4 | -1.5785 | -6.96E-02 | 6.4E-02 | 0 | 0 | 0 | 0 |
| 5 | 0.0114 | -7.2E-02 | 1.28E-02 | -6.83E-02 | 1.144E-01 | -1.136E-01 | 6.22E-02 |
| 6 | 0.0789 | -4.11E-02 | 1.03E-02 | -6E-04 | -5.74E-02 | 7.81E-02 | -5.83E-02 |
| 7 | 0 | -1.305E-01 | 4.29E-02 | -1.213E-01 | 1.851E-01 | -1.579E-01 | 7.97E-02 |
| 8 | 0 | -1.024E-01 | 7.6E-02 | -1.473E-01 | 1.804E-01 | -1.345E-01 | 6.01E-02 |
| 9 | 0 | -1.299E-01 | 1.61E-01 | -1.553E-01 | 1.065E-01 | -5.38E-02 | 1.79E-02 |
| 10 | 3.6183 | -1.952E-01 | 1.484E-01 | -1.106E-01 | 6.96E-02 | -3.19E-02 | 9.1E-03 |
| 11 | -19.534 | -2.62E-02 | -1.42E-02 | 1.7E-03 | 2E-03 | -1.3E-03 | 3E-04 |
| 12 | -0.7774 | 9.34E-02 | -7.01E-02 | 2.45E-02 | -5.8E-03 | 1.2E-03 | 2E-04 |
| 13 | -17.906 | -1.04E-01 | 8.7E-03 | 1.02E-02 | -3.6E-03 | 6E-04 | -5E-05 |
| 14 | -0.5975 | -1.12E-09 | 3.66E-02 | -9E-03 | 1.6E-03 | -2E-04 | 2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.686 | mm | 0.098 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.904 mm follows from the table.
