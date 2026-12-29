# Endoscope objective, 7 elements, 1 mm

- lens: US4867546A/embodiment-10
- source: US4867546A
- example: Embodiment 10, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 56.45
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 7 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 56.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 56.455 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.8227 | 0.6155 | 1.883 / 40.78 | element 1, asphere |
| 2 | 1.7026 | 1.0434 | air |  |
| 3 | 2.3876 | 0.4505 | 1.788 / 47.43 | element 2 |
| 4 | 0.9653 | 0.8366 | air |  |
| 5 | infinity | 0.1222 | air | stop |
| 6 | -7.1626 | 1.166 | 1.58913 / 60.97 | element 3 |
| 7 | -1.5456 | 0.6796 | air |  |
| 8 | -5.629 | 1.1942 | 1.58913 / 60.97 | element 4 |
| 9 | -2.7189 | 0.1287 | air |  |
| 10 | 3.5875 | 2.0335 | 1.618 / 63.38 | element 5 |
| 11 | -2.1429 | 0.352 | 1.84666 / 23.9 | element 6 |
| 12 | 20.9041 | 0.5519 | air |  |
| 13 | 2.1991 | 2.2863 | 1.49109 / 57 | element 7, asphere |
| 14 | infinity | -0.050803 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 9.6277E-03 |
| 13 | 0 | -3.2235E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
