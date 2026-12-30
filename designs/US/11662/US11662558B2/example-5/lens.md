# Miniature camera lens, 5 elements, 1.84 mm

- lens: US11662558B2/example-5
- source: US11662558B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.84
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens group". It
has 5 elements and 10 aspheric surfaces. The focal length is 1.84 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2645 | 0.23 | 1.55 / 56.1 | element 1, asphere |
| 2 | 1.338 | 0.3123 | air | asphere |
| 3 | infinity | 0.0674 | air | stop in the patent, stop |
| 4 | 6.244 | 0.5176 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -2.032 | 0.1517 | air | 4 in the patent, asphere |
| 6 | 2.0875 | 0.2556 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 2.3534 | 0.1858 | air | 6 in the patent, asphere |
| 8 | -7.1761 | 0.8975 | 1.54 / 55.9 | 7 in the patent, element 4, asphere |
| 9 | -0.8207 | 0.03 | air | 8 in the patent, asphere |
| 10 | 1.4187 | 0.4493 | 1.62 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 0.61 | 0.4931 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.4375 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.735 | 5.423E-01 | -1.5656E+00 | 1.0296E+01 | -5.4399E+01 | 1.9174E+02 | -4.3678E+02 | 6.1553E+02 |
| 2 | 0 | 1.0658E+00 | -7.5265E+00 | 1.4326E+02 | -1.6565E+03 | 1.2275E+04 | -5.7428E+04 | 1.6451E+05 |
| 4 | -2.3046 | -8.6836E-02 | 5.0146E-01 | -2.6684E+01 | 3.949E+02 | -3.6908E+03 | 2.1661E+04 | -7.9346E+04 |
| 5 | 0 | -7.7575E-01 | 3.5572E-01 | 6.34E+00 | -6.583E+01 | 2.9165E+02 | -7.3219E+02 | 8.9015E+02 |
| 6 | -16.8435 | -6.5769E-01 | -2.6411E-01 | 1.2565E+01 | -9.8178E+01 | 4.2628E+02 | -1.1425E+03 | 1.8612E+03 |
| 7 | 0 | -4.0689E-01 | -6.3691E-01 | 7.7122E+00 | -3.3814E+01 | 8.9315E+01 | -1.5043E+02 | 1.5777E+02 |
| 8 | 51.6087 | 1.6982E-01 | -5.948E-01 | 1.1358E+00 | 1.6276E+00 | -1.1398E+01 | 2.3692E+01 | -2.5872E+01 |
| 9 | -2.0569 | 8.7148E-02 | 6.5591E-02 | -3.7162E-01 | 2.0652E-01 | 1.0729E+00 | -2.532E+00 | 2.5848E+00 |
| 10 | -3.2561 | -7.1324E-01 | 7.3165E-01 | -9.487E-01 | 1.0534E+00 | -8.4028E-01 | 4.2419E-01 | -1.1762E-01 |
| 11 | -4.2905 | -3.8461E-01 | 4.5771E-01 | -4.3498E-01 | 3.1049E-01 | -1.5774E-01 | 5.4341E-02 | -1.1964E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.8934E+02 | 1.6611E+02 |
| 2 | -2.6253E+05 | 1.777E+05 |
| 4 | 1.6534E+05 | -1.5047E+05 |
| 5 | -1.2836E+02 | -5.5493E+02 |
| 6 | -1.6728E+03 | 6.339E+02 |
| 7 | -9.3431E+01 | 2.3802E+01 |
| 8 | 1.495E+01 | -3.611E+00 |
| 9 | -1.2818E+00 | 2.4294E-01 |
| 10 | 1.5777E-02 | -1.0236E-03 |
| 11 | 1.5103E-03 | -8.2679E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.84 | mm | 0.00736 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
