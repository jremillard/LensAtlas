# Zoom projection lens, 12 elements, 1 mm

- lens: US7542213B2/table-5
- source: US7542213B2
- example: Table 5, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 29.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Projecting zoom lens and projection
display device". It has 12 elements and 4 aspheric surfaces. The focal length is 1 mm, with a half
field of 29.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 29.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9636 | 0.1815 | 1.62041 / 60.3 | element 1 |
| 2 | 1.1373 | 0.4958 | air |  |
| 3 | -4.9395 | 0.0934 | 1.51633 / 64.1 | element 2 |
| 4 | 3.768 | 0.0104 | air |  |
| 5 | 2.2411 | 0.1556 | 1.51007 / 56.2 | element 3, asphere |
| 6 | 1.5649 | 1.2126 | air | asphere |
| 7 | 3.9259 | 0.2455 | 1.834 / 37.2 | element 4 |
| 8 | -8.9035 | 0.5965 | air |  |
| 9 | infinity | 0.1757 | air | stop |
| 10 | 2.2397 | 0.3642 | 1.79952 / 42.2 | element 5 |
| 11 | -2.1408 | 0.0783 | 1.7552 / 27.5 | element 6 |
| 12 | 5.1786 | 0.9443 | air |  |
| 13 | 1.9797 | 0.1753 | 1.72342 / 38 | element 7 |
| 14 | -12.693 | 0.0515 | air |  |
| 15 | 5.8648 | 0.0778 | 1.68893 / 31.1 | element 8, asphere |
| 16 | 1.086 | 0.2291 | air | asphere |
| 17 | -0.899 | 0.0714 | 1.8061 / 33.3 | element 9 |
| 18 | 3.0722 | 0.3494 | 1.51633 / 64.1 | element 10 |
| 19 | -1.1474 | 0.0276 | air |  |
| 20 | 13.9812 | 0.3438 | 1.62041 / 60.3 | element 11 |
| 21 | -1.4624 | 0.0259 | air |  |
| 22 | 4.2703 | 0.2753 | 1.62041 / 60.3 | element 12 |
| 23 | -3.5913 | 0.3805 | air |  |
| 24 | infinity | 1.543 | 1.51633 / 64.1 |  |
| 25 | infinity | -0.00012 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | -0.0039 | 1.0954E-02 | 5.4319E-02 | -2.5318E-02 | -4.7108E-02 | 4.6723E-02 | 7.7821E-05 |
| 6 | -0.5801 | -4.0237E-02 | 6.1438E-02 | -1.3953E-02 | -1.4472E-01 | 1.856E-01 | -6.1613E-02 |
| 15 | 0 | -4.0459E-01 | 5.3221E-01 | -1.1063E+00 | 1.7673E+00 | 0 | 0 |
| 16 | 0 | -3.0799E-01 | 4.3593E-01 | -6.7514E-01 | 5.1328E-01 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
