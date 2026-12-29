# Zoom lens, 4 elements, 9 to 18 mm, f/3.5 to 4

- lens: US4999007A/embodiment-4
- source: US4999007A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 18
- f_number: 3.5 to 4
- half_field_deg: 24.5 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 4 elements
and 2 aspheric surfaces. The focal length is 9 to 18 mm at f/3.5 to 4, with a half field of 24.5 to
12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d3 | d9 |
|---|---|---|---|---|---|---|
| 1 | 9 | 3.5 | 24.5 | 42.305 | 8.855 | 16.621646 |
| 2 | 12 | not given | not given | 24.518 | 7.585 | 17.891446 |
| 3 | 18 | 4 | 12.5 | 8 | 5.045 | 20.431157 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.2227 | 2 | 1.6968 / 56.49 | element 1 |
| 2 | 10.919 | d2 | air | asphere |
| 3 | infinity | d3 | air | stop |
| 4 | 10.7105 | 3.7453 | 1.788 / 47.38 | element 2 |
| 5 | -43.628 | 1.1252 | air |  |
| 6 | -10.1391 | 0.7777 | 1.7847 / 26.3 | element 3 |
| 7 | 17.2459 | 1.0314 | air |  |
| 8 | -50.0583 | 2.217 | 1.804 / 46.57 | element 4 |
| 9 | -8.3168 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.4187E-05 | 2.1916E-07 | -8.0249E-09 |
| 9 | 0 | 9.7388E-05 | 2.0677E-06 | -9.2816E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 24.5 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
