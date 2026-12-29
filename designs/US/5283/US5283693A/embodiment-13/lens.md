# Zoom lens, 7 elements, 24.7 to 48.5 mm, f/4.65 to 5.8

- lens: US5283693A/embodiment-13
- source: US5283693A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 4.65 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 24.7 to 48.5 mm at f/4.65 to 5.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d6 | d15 |
|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.65 | not given | 5.453 | 8.688 | 31.090762 |
| 2 | 34.6 | 5.3 | not given | 1.78 | 5.277 | 39.628814 |
| 3 | 48.5 | 5.8 | not given | 1.5 | 0.5 | 51.591536 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.179 | 1.838 | 1.805 / 40.97 | element 1 |
| 2 | 9.862 | 5.5 | air |  |
| 3 | 22.194 | 2.683 | 1.80518 / 25.43 | element 2 |
| 4 | 47.568 | 0.035 | 1.5179 / 52.31 | element 3 |
| 5 | 26.527 | d5 | air | asphere |
| 6 | infinity | d6 | air |  |
| 7 | 12.678 | 2.601 | 1.67 / 57.07 | element 4 |
| 8 | 28.414 | 2.028 | air |  |
| 9 | infinity | 2.2 | air | stop |
| 10 | 18.167 | 2.385 | 1.67 / 57.07 | element 5 |
| 11 | -121.037 | 0.998 | air |  |
| 12 | -367.482 | 1.556 | 1.84506 / 23.66 | element 6, asphere |
| 13 | 22.731 | 2.923 | air | asphere |
| 14 | -47.557 | 1.761 | 1.65446 / 33.86 | element 7 |
| 15 | -30.983 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.6151E-05 | -5.4579E-05 | -4.114E-06 | -2.3332E-08 | -8.2596E-09 | -1.8919E-09 | -1.9337E-10 |
| 12 | 0 | 0 | -2.5333E-05 | 0 | -2.6488E-06 | 0 | -4.129E-09 | 0 |
| 13 | 0 | 0 | 1.0046E-04 | 0 | -1.627E-06 | 0 | -1.4839E-08 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 5 | -1.0578E-11 | -2.3857E-13 | -2.5381E-14 |
| 12 | -2.6212E-11 | 0 | -1.3348E-13 |
| 13 | 1.6979E-10 | 0 | 1.6046E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 34.6 | mm | 0.138 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
