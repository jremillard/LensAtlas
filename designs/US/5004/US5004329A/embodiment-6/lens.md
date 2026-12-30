# Zoom lens, 12 elements, 36.2 to 101.3 mm, f/4.65 to 6.7

- lens: US5004329A/embodiment-6
- source: US5004329A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.3
- f_number: 4.65 to 6.7
- half_field_deg: 30.7 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 12
elements and 3 aspheric surfaces. The focal length is 36.2 to 101.3 mm at f/4.65 to 6.7, with a half
field of 30.7 to 11.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 30.7 | 1.8 | 11.163 | 6.862927 |
| 2 | 60.5 | not given | not given | 9.824 | 5.056 | 22.309592 |
| 3 | 101.3 | 6.7 | 11.9 | 13.293 | 0.8 | 49.719556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.5189 | 1 | 1.85026 / 32.28 | element 1 |
| 2 | 17.3945 | 3 | 1.6516 / 58.52 | element 2 |
| 3 | 24.6805 | 0.15 | air |  |
| 4 | 17.0385 | 3 | 1.60311 / 60.7 | element 3 |
| 5 | 52.159 | d5 | air |  |
| 6 | -16.4636 | 0.8 | 1.7725 / 49.66 | element 4 |
| 7 | 32.5713 | 0.8724 | air |  |
| 8 | 43.1827 | 2.2 | 1.84666 / 23.78 | element 5 |
| 9 | -25.3797 | 1 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 32.4446 | 2.4 | 1.60311 / 60.7 | element 6 |
| 12 | -27.7269 | 0.4699 | air |  |
| 13 | -17.7748 | 0.8 | 1.78472 / 25.68 | element 7 |
| 14 | 31.4495 | 3.2 | 1.60311 / 60.7 | element 8 |
| 15 | -12.5572 | d15 | air | asphere |
| 16 | -68.6352 | 4.2 | 1.80518 / 25.43 | element 9 |
| 17 | -18.5557 | 1 | 1.7725 / 49.66 | element 10 |
| 18 | -34.4687 | 0.2 | air |  |
| 19 | -66.0655 | 1 | 1.7725 / 49.66 | element 11 |
| 20 | 78.8914 | 4.6 | air |  |
| 21 | -16.9865 | 1.2 | 1.7725 / 49.66 | element 12, asphere |
| 22 | -79.2636 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -1.6914 | -3.1449E-05 | -1.3227E-07 |
| 21 | 0.3581 | 3.0957E-05 | 4.3586E-08 |
| 22 | 17.6572 | 6.1244E-07 | -7.6275E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 15, A6. The table gives 1.3227E-07, and this file uses -1.3227E-07
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 25 times smaller, and over the field about 3 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
