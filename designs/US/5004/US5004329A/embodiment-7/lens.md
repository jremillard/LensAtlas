# Zoom lens, 12 elements, 36.2 to 101.3 mm, f/4.65 to 6.7

- lens: US5004329A/embodiment-7
- source: US5004329A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.3
- f_number: 4.65 to 6.7
- half_field_deg: 30.85 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 12
elements and 2 aspheric surfaces. The focal length is 36.2 to 101.3 mm at f/4.65 to 6.7, with a half
field of 30.85 to 11.9 degrees. The table gives 3 positions.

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
| 1 | 36.2 | 4.65 | 30.85 | 1.8 | 11.129 | 6.992553 |
| 2 | 60.5 | not given | not given | 9.382 | 5.135 | 21.501534 |
| 3 | 101.3 | 6.7 | 11.9 | 13.738 | 0.8 | 46.149949 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.0242 | 1 | 1.834 / 37.16 | element 1 |
| 2 | 12.9247 | 3.2 | 1.6516 / 58.52 | element 2 |
| 3 | 19.8891 | 0.15 | air |  |
| 4 | 14.8525 | 3.4 | 1.60311 / 60.7 | element 3 |
| 5 | 43.8371 | d5 | air |  |
| 6 | -18.4385 | 0.8 | 1.7725 / 49.66 | element 4 |
| 7 | 40.2655 | 1.4968 | air |  |
| 8 | 37.0092 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | -40.0129 | 1 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 32.0959 | 2.4 | 1.60311 / 60.7 | element 6 |
| 12 | -23.4848 | 0.5997 | air |  |
| 13 | -18.3541 | 0.8 | 1.78472 / 25.68 | element 7 |
| 14 | 39.2988 | 2.4 | 1.60311 / 60.7 | element 8 |
| 15 | -14.2198 | d15 | air | asphere |
| 16 | -31.6191 | 1 | 1.7725 / 49.66 | element 9 |
| 17 | 90.723 | 2.6 | 1.80518 / 25.43 | element 10 |
| 18 | -49.6815 | 0.2 | air |  |
| 19 | -49.6815 | 2.8 | 1.68893 / 31.08 | element 11 |
| 20 | -28.3231 | 2 | air | asphere |
| 21 | -14.7992 | 1.2 | 1.7725 / 49.66 | element 12 |
| 22 | -355.8696 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -2.0048 | -1.6226E-05 | 2.8923E-07 | -6.0952E-09 |
| 20 | 3.6353 | -2.303E-05 | -4.6389E-08 | 5.7014E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
