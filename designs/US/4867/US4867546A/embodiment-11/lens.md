# Endoscope objective, 6 elements, 1 mm

- lens: US4867546A/embodiment-11
- source: US4867546A
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2681 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 1.04 | 1.4189 | air |  |
| 3 | 2.1359 | 0.5362 | 1.5927 / 35.29 | element 2 |
| 4 | -1.5405 | 0.2145 | 1.834 / 37.16 | element 3 |
| 5 | -3.9303 | 0.0536 | air |  |
| 6 | infinity | 0.0536 | air | stop |
| 7 | 3.1352 | 0.5898 | 1.62041 / 60.27 | element 4 |
| 8 | -0.6278 | 0.2145 | 1.80518 / 25.43 | element 5 |
| 9 | -1.2322 | 0.8609 | air |  |
| 10 | -2.2697 | 0.2681 | 1.84666 / 23.88 | element 6 |
| 11 | -1.91 | 0.627744 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 3.9752E-03 |
| 11 | 0 | 2.5509E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
