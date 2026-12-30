# Miniature camera lens, 4 elements, 3.252 mm

- lens: US8817388B2/table-4
- source: US8817388B2
- example: Table 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.252
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging device". It has 4
elements and 6 aspheric surfaces. The focal length is 3.252 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0515 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.159 | 0.509 | 1.544 / 56.1 | element 1, asphere |
| 2 | -16.447 | 0.103 | air |  |
| 3 | -7.686 | 0.26 | 1.635 / 24 | element 2, asphere |
| 4 | 2.963 | 0.564 | air |  |
| 5 | -1.955 | 0.731 | 1.544 / 56.1 | element 3, asphere |
| 6 | -0.701 | 0.151 | air | asphere |
| 7 | -3.911 | 0.391 | 1.531 / 55.8 | element 4, asphere |
| 8 | 1.128 | 0.547 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.3 | air |  |
| 11 | infinity | -0.00618 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.426164 | 2.71019E-02 | -1.48482E-01 | 5.87979E-01 | -1.35082E+00 | 6.70213E-01 | 0 |
| 2 | -184.241 | -2.95355E-02 | -4.86392E-01 | 3.56905E-01 | -4.15418E-01 | 3.15168E-01 | 0 |
| 3 | -0.907546 | 6.33457E-02 | -6.06635E-01 | 1.74126E-01 | 9.13539E-01 | -4.04908E-01 | 0 |
| 4 | 7.02391 | 1.20785E-01 | -3.21712E-01 | 2.62573E-01 | 1.83983E-01 | 6.01569E-03 | 0 |
| 5 | -0.361652 | -4.60603E-01 | 8.54993E-01 | -2.42953E+00 | 2.97221E+00 | -1.40118E+00 | -6.08163E-01 |
| 6 | -2.92191 | -1.42944E-01 | -2.36581E-02 | -3.28798E-02 | 4.59023E-02 | -3.86645E-02 | 4.48264E-02 |
| 7 | -1188.23 | -2.18041E-01 | 2.71431E-02 | 9.37981E-02 | -5.65543E-02 | 1.28967E-02 | -1.07528E-03 |
| 8 | -6.82416 | -1.79606E-01 | 9.34592E-02 | -4.31209E-02 | 1.28191E-02 | -1.95671E-03 | 1.04931E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.252 | mm | 0.013 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints A8 of surface 2 as 3.56905E+01. With 3.56905E-01 the lens is sharp on the axis
  within a few um per mm of focal length; with the printed number it is several hundred um off, so
  it is a misprint. The table has the corrected number. Rays at the edge of the field are still not
  sharp.
