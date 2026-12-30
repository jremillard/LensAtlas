# Zoom lens, 7 elements, 8.1 to 15.7 mm, f/2.84 to 3.25

- lens: US7075733B2/embodiment-2
- source: US7075733B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 15.7
- f_number: 2.84 to 3.25
- half_field_deg: 22.45 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 8.1 to 15.7 mm
at f/2.84 to 3.25, with a half field of 22.45 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 2.84 | 22.45 | 11.58 | 7.15 | 3.47 | 2.143369 |
| 2 | 11 | not given | not given | 5.64 | 11.31 | 2.59 | 2.138414 |
| 3 | 15.7 | 3.25 | 12.05 | 0.65 | 17.45 | 1.2 | 2.14284 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -778.924 | 2.5 | 1.638539 / 55.4 | element 1 |
| 2 | 6.918 | 3.57 | air |  |
| 3 | 50.577 | 2.5 | 1.84666 / 23.8 | element 2, asphere |
| 4 | -74.47 | d4 | air |  |
| 5 | infinity | 1.03 | air | stop |
| 6 | 6.361 | 2.79 | 1.73077 / 40.5 | element 3, asphere |
| 7 | 58.02 | 0.73 | 1.698947 / 30.1 | element 4 |
| 8 | 5.84 | 0.87 | air |  |
| 9 | 20.744 | 0.73 | 1.84666 / 23.8 | element 5 |
| 10 | 8.821 | 2.65 | 1.696797 / 55.5 | element 6 |
| 11 | -16.616 | d11 | air |  |
| 12 | 20.287 | 2.21 | 1.589129 / 61.3 | element 7, asphere |
| 13 | -2587.247 | d13 | air |  |
| 14 | infinity | 2 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.7506E-04 | 2.03087E-06 | -3.81094E-08 | 1.65002E-09 |
| 6 | -1.65377 | 5.70807E-04 | 1.04001E-07 | 4.58874E-08 | 0 |
| 12 | 0 | -2.4356E-05 | -2.26966E-08 | 4.72288E-09 | -3.66244E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 15.7 | mm | 0.0628 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms of surface 12 stand in the text without the name of the surface. They follow those of
  surface 6, and the asterisk at R12 marks it as the third asphere.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
