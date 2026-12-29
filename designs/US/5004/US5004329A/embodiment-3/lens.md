# Zoom lens, 11 elements, 36.2 to 101.3 mm, f/4.65 to 6.7

- lens: US5004329A/embodiment-3
- source: US5004329A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.3
- f_number: 4.65 to 6.7
- half_field_deg: 31.1 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 11
elements and 2 aspheric surfaces. The focal length is 36.2 to 101.3 mm at f/4.65 to 6.7, with a half
field of 31.1 to 11.95 degrees. The table gives 3 positions.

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
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 31.1 | 1.6 | 11.243 | 6.886945 |
| 2 | 60.5 | not given | not given | 9.263 | 5.138 | 22.685633 |
| 3 | 101.3 | 6.7 | 11.95 | 13.351 | 0.8 | 49.870513 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.4871 | 1 | 1.85026 / 32.28 | element 1 |
| 2 | 16.7607 | 3 | 1.6516 / 58.52 | element 2 |
| 3 | 24.5303 | 0.15 | air |  |
| 4 | 16.4144 | 3 | 1.60311 / 60.7 | element 3 |
| 5 | 46.839 | d5 | air |  |
| 6 | -16.6003 | 0.8 | 1.7725 / 49.66 | element 4 |
| 7 | 33.9165 | 0.9389 | air |  |
| 8 | 41.7858 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | -26.1098 | 1 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 33.6148 | 2.2 | 1.60311 / 60.7 | element 6 |
| 12 | -28.8448 | 0.5231 | air |  |
| 13 | -17.6954 | 0.8 | 1.78472 / 25.68 | element 7 |
| 14 | 30.9694 | 2.8 | 1.60311 / 60.7 | element 8 |
| 15 | -12.171 | d15 | air | asphere |
| 16 | -67.6147 | 4.2 | 1.80518 / 25.43 | element 9 |
| 17 | -17.2596 | 1 | 1.7725 / 49.66 | element 10 |
| 18 | 139.7842 | 4.4 | air |  |
| 19 | -16.1831 | 1.2 | 1.7725 / 49.66 | element 11, asphere |
| 20 | -40.4614 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -1.6526 | -3.3961E-05 | -9.5783E-08 |
| 19 | 0.0917 | 2.7982E-05 | 1.5301E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
