# Miniature camera lens, 4 elements, 5.15 mm

- lens: US7755851B2/embodiment-2
- source: US7755851B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 2.8
- half_field_deg: 30.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature imaging
optical system". It has 4 elements and 8 aspheric surfaces. The focal length is 5.15 mm at f/2.8,
with a half field of 30.25 degrees.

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
- Half field: 30.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9718 | 0.6696 | 1.544 / 55.9 | element 1, asphere |
| 2 | -27.967 | 0.0731 | air | asphere |
| 3 | 3.4409 | 0.4688 | 1.632 / 23.3 | element 2, asphere |
| 4 | 1.5135 | 0.5952 | air | asphere |
| 5 | 12.8034 | 0.4337 | 1.632 / 23.3 | element 3, asphere |
| 6 | 11.4762 | 0.8337 | air | asphere |
| 7 | 2.1428 | 0.9125 | 1.544 / 55.9 | element 4, asphere |
| 8 | 2.418 | 1 | air | asphere |
| 9 | infinity | 0.3 | 1.523 / 54.3 |  |
| 10 | infinity | 0.4334 | air |  |
| 11 | infinity | 0.004074 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.902 | -8.511E-02 | 5.351E-01 | -1.385E+00 | 2.005E+00 | -1.454E+00 | 4.039E-01 | 0 | 0 |
| 2 | -3 | -1.724E-01 | 4.064E-01 | -3.218E-01 | -2.376E-01 | 3.672E-01 | 1.344E-01 | -1.543E-01 | -1.52E-01 |
| 3 | 0.4316 | -8.622E-02 | 4.339E-02 | -2.947E-02 | 1.272E-01 | -1.773E-01 | -2.869E-02 | 8.523E-02 | 3.695E-02 |
| 4 | -1.676 | -3.77E-02 | 7.382E-02 | -2.995E-01 | 5.424E-01 | -2.374E-01 | -2.234E-01 | 8.789E-02 | 1.399E-01 |
| 5 | -0.7591 | -7.512E-02 | 2.566E-02 | -1.831E-01 | 1.32E-01 | 2.832E-01 | -2.568E-01 | -1.866E-01 | 1.189E-01 |
| 6 | -1 | -4.779E-02 | -1.787E-01 | 1.136E-01 | 1.043E-01 | -1.77E-01 | 1.729E-01 | -8.496E-02 | -5.505E-02 |
| 7 | -1.004 | 9.147E-02 | -4.446E-01 | 5.12E-01 | -5.744E-01 | 6.125E-01 | -4.96E-01 | 2.73E-01 | -9.417E-02 |
| 8 | -1.355 | 1.139E-01 | -4.173E-01 | 3.742E-01 | -8.794E-02 | -2.65E-01 | 4.075E-01 | -2.885E-01 | 1.136E-01 |

| surface | A20 | A22 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | -2.943E-02 | 1.175E-01 |
| 3 | -1.588E-02 | -8.712E-03 |
| 4 | 1.729E-02 | -5.998E-02 |
| 5 | 1.675E-01 | -1.058E-01 |
| 6 | 8.543E-02 | -2.747E-02 |
| 7 | 1.816E-02 | -1.488E-03 |
| 8 | -2.394E-02 | 2.109E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Surface 3: the patent prints A16 = 0.8523E-00. The numbers of the first embodiment are the same
  lens at a slightly other scale and give about 0.085, so 0.8523E-01 is used.
- With the printed aspheres the lens is not sharp at the rim of the beam, and rays beyond about 22
  degrees do not reach the image. The equation of the aspheres is only an image in the patent;
  perhaps it has a scale that the text does not give. The focal length does not depend on it.
