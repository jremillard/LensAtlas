# Zoom lens, 12 elements, 4.1 to 14.1 mm

- lens: US5999324A/embodiment-5
- source: US5999324A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 14.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system for focusing an object up on an
image surface of a solid-state image device". It has 12 elements and 2 aspheric surfaces. The focal
length is 4.1 to 14.1 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 4.1 | not given | not given | 0.8 | 4.358 | 1 | 0.88134 |
| 2 | 7.3 | not given | not given | 2.143 | 1.606 | 3.852 | 0.879324 |
| 3 | 14.1 | not given | not given | 8.69 | 0.35 | 5.508 | 0.877659 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.833 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 14.925 | 2.7 | 1.58913 / 61.11 | element 2 |
| 3 | 186.013 | 0.1 | air |  |
| 4 | 23.993 | 1.7 | 1.6228 / 56.88 | element 3 |
| 5 | 68.71 | d5 | air |  |
| 6 | 41.212 | 0.8 | 1.78831 / 47.32 | element 4, asphere |
| 7 | 2.719 | 1.35 | air |  |
| 8 | -20.759 | 0.8 | 1.78831 / 47.32 | element 5 |
| 9 | 8.362 | 0.05 | air |  |
| 10 | 5.009 | 1.5 | 1.75 / 25.14 | element 6 |
| 11 | -128.66 | 0.05 | air |  |
| 12 | 82.283 | 0.8 | 1.80741 / 31.59 | element 7 |
| 13 | 26.63 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 3.483 | 2.2 | 1.6779 / 55.38 | element 8 |
| 16 | -4.17 | 0.15 | air |  |
| 17 | -3.558 | 0.8 | 1.80518 / 25.43 | element 9 |
| 18 | -63.536 | 0.1 | air |  |
| 19 | 13.447 | 1 | 1.58144 / 40.89 | element 10 |
| 20 | -11.678 | 0.25 | air |  |
| 21 | -7.226 | 1.15 | 1.78831 / 47.32 | element 11, asphere |
| 22 | -18.72 | d22 | air |  |
| 23 | infinity | 4.3 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 1.5 | 1.5168 / 64.2 | element 12 |
| 26 | -7.521 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.4369E-04 | 1.979E-05 | -1.5019E-07 | 4.0488E-09 | -1.6614E-09 |
| 21 | 0 | -7.4934E-03 | 1.8143E-03 | -2.3089E-03 | 9.2684E-04 | -1.457E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 7.3 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 14.1 | mm | 0.0564 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
