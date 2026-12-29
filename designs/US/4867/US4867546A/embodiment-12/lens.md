# Endoscope objective, 6 elements, 1 mm

- lens: US4867546A/embodiment-12
- source: US4867546A
- example: Embodiment 12, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 25.003 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2772 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.8565 | 1.5573 | air |  |
| 3 | 2.4166 | 0.5543 | 1.5927 / 35.29 | element 2 |
| 4 | -2.1023 | 0.2217 | 1.834 / 37.16 | element 3 |
| 5 | -3.7245 | 0.0554 | air |  |
| 6 | infinity | 0.0554 | air | stop |
| 7 | 3.1854 | 0.6098 | 1.62041 / 60.27 | element 4 |
| 8 | -0.6391 | 0.2217 | 1.80518 / 25.43 | element 5 |
| 9 | -1.2642 | 0.89 | air |  |
| 10 | -1.7084 | 0.2772 | 1.84666 / 23.88 | element 6 |
| 11 | -2.1791 | 0.720439 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 2.5013E-02 | 1.1906E-01 |
| 11 | 0 | 1.1723E-01 | 1.1906E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
