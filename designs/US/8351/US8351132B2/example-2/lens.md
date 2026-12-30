# Miniature camera lens, 5 elements

- lens: US8351132B2/example-2
- source: US8351132B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 9 aspheric surfaces. The patent prints no focal length; the table gives 4.193 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air |  |
| 2 | 1.856 | 1.07 | 1.53367 / 55.87 | element 1, asphere |
| 3 | -5.641 | 0.05 | air | asphere |
| 4 | 53.01 | 0.35 | 1.6142 / 25.6 | element 2, asphere |
| 5 | 2.714 | 0.6 | air | asphere |
| 6 | -3.998 | 0.39 | 1.617 / 27.2 | element 3, asphere |
| 7 | -5.54 | 0.57 | 1.524 / 50.4 | element 4, asphere |
| 8 | -1.132 | 0.31 | air | asphere |
| 9 | -6.676 | 0.5 | 1.53367 / 55.87 | element 5, asphere |
| 10 | 1.553 | 0.6 | air | asphere |
| 11 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.664 | 4.66296E-03 | -1.36071E-02 | 1.86875E-02 | -2.06245E-02 | -5.18466E-03 | 0 |
| 3 | 0.385 | -4.90249E-02 | -2.06081E-02 | 7.38367E-03 | -6.46151E-03 | -5.18466E-03 | 0 |
| 4 | -0.006 | -6.01656E-02 | -1.75157E-02 | 1.69188E-02 | 3.19289E-03 | -5.18466E-03 | -1E-06 |
| 5 | -0.418 | 2.74177E-03 | -1.43877E-03 | -4.05819E-03 | 2.00314E-02 | -5.18466E-03 | 0 |
| 6 | 11.4 | -8.33075E-04 | -1.79773E-02 | 9.93857E-03 | -1.63408E-03 | 0 | 0 |
| 7 | 13.555 | -4.59335E-03 | -1.80069E-02 | -1.14942E-02 | 1.11751E-02 | 0 | 0 |
| 8 | -3.508 | -5.93405E-02 | 7.94457E-03 | 8.39768E-04 | 9.37291E-04 | 0 | 0 |
| 9 | -9.446 | -5.0729E-02 | 4.3814E-03 | 2.8033E-03 | -3.93085E-04 | 0 | 0 |
| 10 | -9.446 | -5.47869E-02 | 1.32154E-02 | -3.18377E-03 | 2.81705E-04 | 1E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.33 | mm | 0.084 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.193 mm follows from the table.
