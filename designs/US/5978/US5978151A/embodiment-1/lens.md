# Zoom lens, 8 elements, 22.5 to 107.28 mm, f/5.9 to 10.1

- lens: US5978151A/embodiment-1
- source: US5978151A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 107.28
- f_number: 5.9 to 10.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system and assembling method of optical
system". It has 8 elements and 5 aspheric surfaces. The focal length is 22.5 to 107.28 mm at f/5.9
to 10.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 5.9 | not given | 0.975 | 1.2 | 8.076 | 5.407812 |
| 2 | 86.02 | 10 | not given | 9.492 | 7.702 | 1.575 | 34.620635 |
| 3 | 107.28 | 10.1 | not given | 10.744 | 8.476 | 0.8 | 43.188304 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.821 | 3.512 | 1.48749 / 70.44 | element 1 |
| 2 | -29.186 | 0.8 | 1.84666 / 23.82 | element 2 |
| 3 | -108.165 | d3 | air |  |
| 4 | -34.769 | 0.8 | 1.85 / 40.04 | element 3 |
| 5 | 11.452 | 0.205 | air |  |
| 6 | 12.452 | 2.6 | 1.7985 / 22.6 | element 4 |
| 7 | 62.752 | 0.8 | air |  |
| 8 | 11.949 | 2.595 | 1.48749 / 70.44 | element 5 |
| 9 | -22.818 | d9 | air | asphere |
| 10 | infinity | 3.319 | air | stop |
| 11 | -5.595 | 0.9 | 1.5834 / 30.23 | element 6, asphere |
| 12 | -6.988 | 0.567 | air | asphere |
| 13 | -31.784 | 3.774 | 1.58913 / 61.11 | element 7 |
| 14 | -7.3 | d14 | air |  |
| 15 | -8.013 | 1.6 | 1.7545 / 51.57 | element 8, asphere |
| 16 | infinity | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | 1.9747007E-05 | 7.7154885E-07 | -7.1781195E-08 | 2.8879144E-09 | -3.7463299E-11 |
| 11 | 0 | -3.359638E-05 | 3.5145739E-07 | -5.6353071E-08 | 5.1675273E-09 | -1.9104404E-11 |
| 12 | 0 | 5.0181255E-04 | 2.1558155E-09 | -2.4517692E-05 | 1.6685729E-06 | -4.5918002E-08 |
| 15 | -0.4601 | 7.341028E-05 | 4.0176103E-07 | -2.2097144E-09 | 1.0862653E-09 | -8.6080466E-12 |
| 16 | 0 | -8.728311E-05 | 6.9193831E-08 | 6.9984864E-09 | -2.5989654E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 86.02 | mm | 0.344 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 107.28 | mm | 0.429 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 15: the heading of its coefficients says "fifth surface (r15)".
