# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4477155A/embodiment-3
- source: US4477155A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of the partial focusing
type". It has 5 elements and one aspheric surface. The focal length is 100 mm at f/2.8, with a half
field of 29.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.024 | 9.57 | 1.7725 / 49.6 | element 1 |
| 2 | 104.343 | 3.58 | air |  |
| 3 | -152.135 | 3.16 | 1.80518 / 25.4 | element 2 |
| 4 | 53.801 | 8.5 | air |  |
| 5 | 46.074 | 8.68 | 1.56732 / 42.8 | element 3 |
| 6 | -30.541 | 2.63 | 1.8061 / 40.9 | element 4 |
| 7 | -51.693 | 19.7 | air |  |
| 8 | -20.103 | 5.26 | 1.49171 / 57.4 | element 5, asphere |
| 9 | -48.07 | 38.326869 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.244E-06 | 5.194E-09 | 3.326E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent numbers the even coefficients a1 to a5 for the powers 2 to 10: a2 belongs to r^4.
