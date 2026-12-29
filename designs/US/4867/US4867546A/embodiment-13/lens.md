# Endoscope objective, 6 elements, 1 mm

- lens: US4867546A/embodiment-13
- source: US4867546A
- example: Embodiment 13, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 49.99
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 49.99 degrees.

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
- Half field: 49.989 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2743 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.8373 | 1.5685 | air |  |
| 3 | 4.2174 | 0.5485 | 1.5927 / 35.29 | element 2 |
| 4 | -10.5058 | 0.2194 | 1.834 / 37.16 | element 3 |
| 5 | -3.4706 | 0.0549 | air |  |
| 6 | infinity | 0.0549 | air | stop |
| 7 | 2.6304 | 0.6034 | 1.62041 / 60.27 | element 4 |
| 8 | -0.7752 | 0.2194 | 1.80518 / 25.43 | element 5 |
| 9 | -1.4995 | 0.8795 | air |  |
| 10 | -2.2103 | 0.2743 | 1.84666 / 23.88 | element 6 |
| 11 | -4.156 | 0.703339 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.5461E-02 | 1.361E-03 |
| 11 | 0 | 1.4239E-01 | 1.9039E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
