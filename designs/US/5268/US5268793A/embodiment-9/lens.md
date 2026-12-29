# Zoom lens, 7 elements, 40.1 to 5.3 mm

- lens: US5268793A/embodiment-9
- source: US5268793A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.1 to 5.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 2 aspheric surfaces. The focal length is 40.1 to 5.3 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.1 | not given | not given | 23.066 | 1.4 | 6.5 | 1.7 | 1.285421 |
| 2 | 25 | not given | not given | 18.23 | 6.236 | 2.966 | 5.234 | 1.285127 |
| 3 | 5.3 | not given | not given | 1.201 | 23.265 | 4.423 | 3.777 | 1.286177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.091 | 1.2 | 1.8335 / 21 | element 1 |
| 2 | 15.354 | 1 | air |  |
| 3 | 16.607 | 3.6 | 1.7725 / 49.77 | element 2 |
| 4 | 390.485 | d4 | air |  |
| 5 | -47.413 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 5.909 | 2.4 | air |  |
| 7 | 26.775 | 1.9 | 1.84506 / 23.66 | element 4, conic |
| 8 | 3820.877 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 10.443 | 3.2 | 1.7725 / 49.77 | element 5, asphere |
| 11 | 29.467 | 3.6 | air |  |
| 12 | 27.088 | 1.1 | 1.8335 / 21 | element 6 |
| 13 | 8.329 | 3.2 | 1.7725 / 49.77 | element 7 |
| 14 | -38.441 | d14 | air | asphere |
| 15 | infinity | 4.84 | 1.5168 / 64.2 |  |
| 16 | infinity | 2.6 | air |  |
| 17 | infinity | 0.59 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.9 | 0 | 0 | 0 | 0 |
| 10 | -0.9 | 3.3018E-04 | 5.978E-06 | -1.3526E-07 | 9.4977E-09 |
| 14 | -0.9 | 1.9506E-04 | 2.6452E-06 | -6.0299E-08 | 2.4435E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.1 | mm | 0.16 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 5.3 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
