# Miniature camera lens, 7 elements, f/1.8

- lens: US10247917B1/embodiment-1
- source: US10247917B1
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The patent prints no focal length; the table gives 3.547 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 1.965.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.121 | 0.351 | 1.544 / 56.1 | element 1, asphere |
| 2 | 7.01 | 0.03 | air | asphere |
| 3 | 2.073 | 0.258 | 1.544 / 56.1 | element 2, asphere |
| 4 | 1.698 | 0.163 | air | asphere |
| 5 | 5.505 | 0.658 | 1.544 / 56.1 | element 3, asphere |
| 6 | -2.74 | 0.031 | air | asphere |
| 7 | -4.684 | 0.23 | 1.64 / 22.4 | element 4, asphere |
| 8 | 9.516 | 0.446 | air | asphere |
| 9 | -4.359 | 0.398 | 1.64 / 22.4 | element 5, asphere |
| 10 | -4.362 | 0.123 | air | asphere |
| 11 | 1.809 | 0.32 | 1.733 / 48.9 | element 6, asphere |
| 12 | 2.747 | 0.582 | air | asphere |
| 13 | 2.181261 | 0.25 | 1.733 / 48.9 | element 7, asphere |
| 14 | 1.104072 | 0.175 | air | asphere |
| 15 | infinity | 0.21 | 1.516 / 64.16 |  |
| 16 | infinity | 0.375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.14359 | 2.8394E-02 | -6.336E-02 | 1.952E-01 | -2.872E-01 | 2.6631E-01 | -1E+00 |
| 2 | 33.348 | -6.8733E-02 | 1.1807E-01 | 3.9546E-01 | 0 | 0 | 0 |
| 3 | -1.3926 | -2.1396E-01 | 1.9465E-01 | 4.1366E-01 | 0 | 0 | 0 |
| 4 | -1.3245 | -1.8408E-01 | 4.5672E-02 | -1.4406E-01 | 0 | 0 | 0 |
| 5 | 7.4402 | -4.0567E-02 | 8.4811E-03 | -4.1424E-01 | 0 | 0 | 0 |
| 6 | -33.676 | -5.041E-01 | 7.968E-01 | -1.0057E+00 | 0 | 0 | 0 |
| 7 | -82.582 | -5.4759E-01 | 7.4122E-01 | -7.3389E-01 | 0 | 0 | 0 |
| 8 | 59.075 | -1.6291E-01 | 1.4883E-01 | -8.9517E-02 | 0 | 0 | 0 |
| 9 | 12.896 | 4.8289E-02 | 1.0318E-01 | -4.1456E-01 | 0 | 0 | 0 |
| 10 | 4.4834 | -1.8428E-01 | 3.4455E-01 | -4.7596E-01 | 0 | 0 | 0 |
| 11 | -2.1424 | -7.8746E-02 | 3.9998E-02 | -1.1179E-01 | 0 | 0 | 0 |
| 12 | -2.2182 | 1.1872E-01 | -2.2002E-01 | 1.3346E-01 | 0 | 0 | 0 |
| 13 | 4.2189 | -2.6508E-01 | 1.0834E-01 | -2.6602E-02 | 0 | 0 | 0 |
| 14 | -9.1396 | -1.6583E-01 | 7.8474E-02 | -3.1146E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.375 | mm | 0.071 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Focal length: 3.547 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 1.805.
