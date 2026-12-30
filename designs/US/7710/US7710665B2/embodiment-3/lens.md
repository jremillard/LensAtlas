# Miniature camera lens, 5 elements, 5.699 mm

- lens: US7710665B2/embodiment-3
- source: US7710665B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.699
- f_number: not given
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging optical
system". It has 5 elements and 6 aspheric surfaces. The focal length is 5.699 mm, with a half field
of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.735 | 0.75 | 1.583 / 59.5 | element 1, asphere |
| 2 | -7.689 | 0.06 | air | asphere |
| 3 | -13.023 | 0.75 | 1.697 / 55.5 | element 2 |
| 4 | -3.88 | 0.35 | 1.62 / 24 | element 3 |
| 5 | 3.86 | 1.13 | air |  |
| 6 | -9.81 | 0.96 | 1.53 / 56.4 | element 4, asphere |
| 7 | -1.323 | 0.23 | air | asphere |
| 8 | -4.397 | 0.72 | 1.53 / 56.4 | element 5, asphere |
| 9 | 2.176 | 1 | air | asphere |
| 10 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.725 | air |  |
| 12 | infinity | 0.005125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.0428486 | 4.4918087E-03 | -1.8359361E-03 | 2.0892503E-03 | 0 | 0 | 0 |
| 2 | -9.8553664 | 2.5552261E-03 | -3.7689347E-03 | 3.045973E-03 | 0 | 0 | 0 |
| 6 | -6.1668088 | -3.1238987E-03 | -1.7622739E-02 | 2.9731584E-03 | -2.611748E-04 | -2.4227073E-06 | 0 |
| 7 | -5.4585377 | -7.1119551E-02 | 2.0222929E-02 | -4.091367E-03 | -6.5337347E-04 | 3.5863311E-04 | 0 |
| 8 | -118.65263 | -6.2162238E-02 | 7.4483816E-03 | 4.787794E-03 | -1.925426E-03 | 2.7713874E-04 | -1.4242005E-05 |
| 9 | -10.484067 | -3.8477969E-02 | 8.2158158E-03 | -1.2012904E-03 | 8.4357363E-05 | -2.6663693E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.699 | mm | 0.0228 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
