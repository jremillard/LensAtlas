# Miniature camera lens, 5 elements, 5.702 mm, f/2.6

- lens: US7710665B2/embodiment-8
- source: US7710665B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.702
- f_number: 2.6
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging optical
system". It has 5 elements and 6 aspheric surfaces. The focal length is 5.702 mm at f/2.6, with a
half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.703 | 1.37 | 1.589 / 61.3 | element 1, asphere |
| 2 | -7.804 | 0.06 | air | asphere |
| 3 | 64.504 | 0.75 | 1.697 / 55.5 | element 2 |
| 4 | -3.485 | 0.4 | 1.62 / 36.3 | element 3 |
| 5 | 3.62 | 0.6 | air |  |
| 6 | -7.003 | 1.5 | 1.53 / 55.8 | element 4, asphere |
| 7 | -1.242 | 0.1 | air | asphere |
| 8 | -6.511 | 0.98 | 1.53 / 55.8 | element 5, asphere |
| 9 | 1.798 | 1 | air | asphere |
| 10 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.0626983 | -1.4143302E-03 | -7.9564963E-04 | 1.7979544E-04 | -2.0075521E-04 | 0 | 0 |
| 2 | 1 | 2.1751188E-03 | -3.9999603E-04 | -2.700247E-04 | -6.428825E-05 | 0 | 0 |
| 6 | -6.6050264 | -2.5578106E-03 | -4.0410798E-03 | 1.9372969E-03 | 2.393026E-04 | -6.7231162E-05 | 0 |
| 7 | -4.5394446 | -6.3214397E-02 | 2.3311673E-02 | -5.0095158E-03 | 4.9383404E-04 | 5.3264947E-05 | 0 |
| 8 | -271.91894 | -3.7552901E-02 | 1.2475464E-03 | 4.676828E-03 | -1.8439892E-03 | 2.9217581E-04 | -1.6536885E-05 |
| 9 | -8.2808962 | -2.8208067E-02 | 5.1888056E-03 | -6.8025761E-04 | 4.098379E-05 | -9.7971673E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.702 | mm | 0.0228 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- K of surface 9 is printed as "-0.82808962E+0", the exponent is cut off. It must be E+01, as in the
  other examples. A12 of surface 9 is printed as -0.97971673E-08 and taken as E-06, near the values
  of the other examples. Real rays then meet within 0.003 mm over the whole field.
