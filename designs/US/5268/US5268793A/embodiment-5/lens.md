# Zoom lens, 8 elements, 40.1 to 5.3 mm

- lens: US5268793A/embodiment-5
- source: US5268793A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.1 to 5.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 40.1 to 5.3 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.1 | not given | not given | 22.326 | 1.4 | 6.5 | 1.7 | 3.666222 |
| 2 | 25 | not given | not given | 17.079 | 6.647 | 2.55 | 5.65 | 3.665247 |
| 3 | 5.3 | not given | not given | 1.2 | 22.526 | 4.787 | 3.413 | 3.663425 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.534 | 1.2 | 1.8335 / 21 | element 1 |
| 2 | 15.626 | 1 | air |  |
| 3 | 17.029 | 3.8 | 1.7725 / 49.77 | element 2 |
| 4 | 1874.274 | d4 | air |  |
| 5 | -54.392 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 5.933 | 2.4 | air |  |
| 7 | 16.783 | 1.9 | 1.8335 / 21 | element 4, asphere |
| 8 | 35.373 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 13.814 | 2.7 | 1.7725 / 49.77 | element 5 |
| 11 | -329.789 | 0.1 | air |  |
| 12 | 10.189 | 2.7 | 1.713 / 53.93 | element 6 |
| 13 | 17.118 | 0.8 | air |  |
| 14 | -361.972 | 1.1 | 1.8335 / 21 | element 7 |
| 15 | 11.508 | 0.9 | air |  |
| 16 | 19.028 | 2.4 | 1.64 / 58.61 | element 8 |
| 17 | -19.283 | d17 | air | asphere |
| 18 | infinity | 4.84 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.5769E-04 | 7.7574E-06 | -6.8977E-08 | 1.2665E-09 |
| 17 | 0 | 3.7525E-04 | -4.8118E-07 | 5.4868E-07 | -2.0924E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.1 | mm | 0.16 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 5.3 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
