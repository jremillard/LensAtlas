# Zoom lens, 13 elements, 10.3 to 20.1 mm, f/4.1

- lens: US7075730B2/embodiment-1
- source: US7075730B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 20.1
- f_number: 4.1
- half_field_deg: 52.9 to 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 10.3 to 20.1 mm
at f/4.1, with a half field of 52.9 to 34.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.1 | 52.9 | 25.35 | 0.56 | 9.33 | 36.545978 |
| 2 | 15.5 | not given | not given | 14.63 | 5.83 | 4.05 | 43.5089 |
| 3 | 20.1 | 4.1 | 34.1 | 9.97 | 8.96 | 0.93 | 50.479197 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.274 | 2.2 | 1.6779 / 55.3 | element 1, asphere |
| 2 | 17.828 | 14.01 | air |  |
| 3 | 1661.193 | 1.2 | 1.834807 / 42.7 | element 2 |
| 4 | 17.632 | 0.15 | 1.49171 / 57.4 | element 3 |
| 5 | 15.816 | 1.3 | air | asphere |
| 6 | 17.928 | 4 | 1.84666 / 23.9 | element 4 |
| 7 | 36.306 | d7 | air |  |
| 8 | 61.096 | 1.1 | 1.834 / 37.2 | element 5 |
| 9 | 12.118 | 5 | 1.526366 / 48.5 | element 6 |
| 10 | -338.384 | 0.09 | air |  |
| 11 | 21.035 | 2.8 | 1.624799 / 47.6 | element 7 |
| 12 | -46.951 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | -31.514 | 1.2 | 1.795274 / 44 | element 8 |
| 15 | 65.002 | 0.32 | air |  |
| 16 | 94.188 | 1 | 1.594947 / 40.7 | element 9 |
| 17 | 17.52 | 3 | 1.764821 / 26.8 | element 10 |
| 18 | -1129.575 | d18 | air |  |
| 19 | 16.616 | 4.4 | 1.43875 / 95 | element 11 |
| 20 | -25.027 | 0.09 | air |  |
| 21 | -90.406 | 0.75 | 1.834 / 37.2 | element 12 |
| 22 | 13.774 | 5 | 1.48749 / 70.2 | element 13 |
| 23 | -25.212 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.02239E-05 | -4.37934E-08 | 6.66016E-11 | -4.35169E-14 | 9.13878E-18 |
| 5 | 0 | -9.41879E-06 | -2.53762E-07 | 6.33799E-10 | 1.28832E-12 | -5.07824E-15 |
| 23 | 0 | 5.81996E-05 | 2.75462E-07 | 1.13007E-09 | 3.0435E-11 | -2.12316E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 15.5 | mm | 0.062 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 20.1 | mm | 0.0804 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
