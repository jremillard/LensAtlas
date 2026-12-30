# Miniature camera lens, 5 elements, 5.698 mm

- lens: US7710665B2/embodiment-7
- source: US7710665B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.698
- f_number: not given
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging optical
system". It has 5 elements and 6 aspheric surfaces. The focal length is 5.698 mm, with a half field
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
| 1 | 3.504 | 1.31 | 1.583 / 59.5 | element 1, asphere |
| 2 | -8.515 | 0.06 | air | asphere |
| 3 | -970.48 | 0.75 | 1.697 / 55.5 | element 2 |
| 4 | -3.286 | 0.4 | 1.626 / 35.7 | element 3 |
| 5 | 4.029 | 0.59 | air |  |
| 6 | -6.189 | 1.5 | 1.53 / 55.8 | element 4, asphere |
| 7 | -1.242 | 0.1 | air | asphere |
| 8 | -6.7 | 1.02 | 1.53 / 55.8 | element 5, asphere |
| 9 | 1.825 | 1 | air | asphere |
| 10 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.74 | air |  |
| 12 | infinity | -0.000829 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.4045497 | 8.4451792E-04 | -4.2054495E-04 | 5.749399E-05 | 0 | 0 | 0 |
| 2 | -2.1786858 | 2.6788989E-03 | -3.305756E-04 | -2.249652E-05 | 0 | 0 | 0 |
| 6 | -5.7449311 | -5.5557284E-03 | -3.9961728E-03 | 2.3856754E-03 | 3.787786E-04 | -1.1866362E-04 | 0 |
| 7 | -4.3589901 | -6.6061728E-02 | 2.4625322E-02 | -5.5145594E-03 | 6.8396704E-04 | 3.6316273E-05 | 0 |
| 8 | -276.30058 | -3.8168355E-02 | 2.0033801E-03 | 4.5665379E-03 | -1.8587805E-03 | 2.9309567E-04 | -1.6259895E-05 |
| 9 | -8.0532088 | -2.8782443E-02 | 5.5680728E-03 | -7.6609817E-04 | 4.9680791E-05 | -1.3306263E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.698 | mm | 0.0228 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
