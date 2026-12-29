# Zoom lens, 11 elements, 36.2 to 101.3 mm, f/4.65 to 6.7

- lens: US5004329A/embodiment-2
- source: US5004329A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.3
- f_number: 4.65 to 6.7
- half_field_deg: 31 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 11
elements and 2 aspheric surfaces. The focal length is 36.2 to 101.3 mm at f/4.65 to 6.7, with a half
field of 31 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 31 | 1.8 | 11.106 | 6.986371 |
| 2 | 60.5 | not given | not given | 10.916 | 5.105 | 21.361304 |
| 3 | 101.3 | 6.7 | 11.9 | 14.914 | 0.8 | 47.251217 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.5186 | 1 | 1.85026 / 32.28 | element 1 |
| 2 | 15.8804 | 0.2 | air |  |
| 3 | 15.6426 | 3 | 1.6516 / 58.52 | element 2 |
| 4 | 33.7688 | 0.15 | air |  |
| 5 | 16.0462 | 2.6 | 1.60311 / 60.7 | element 3 |
| 6 | 29.9798 | d6 | air |  |
| 7 | -14.6206 | 0.8 | 1.7725 / 49.66 | element 4 |
| 8 | 37.2143 | 0.4 | air |  |
| 9 | 40.1418 | 2.2 | 1.84666 / 23.78 | element 5 |
| 10 | -19.4293 | 1 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 28.6091 | 2.2 | 1.60311 / 60.7 | element 6 |
| 13 | -38.1434 | 0.55 | air |  |
| 14 | -17.2396 | 0.8 | 1.78472 / 25.68 | element 7 |
| 15 | 18.9517 | 2.8 | 1.60311 / 60.7 | element 8 |
| 16 | -11.9431 | d16 | air | asphere |
| 17 | -20.3877 | 1 | 1.7725 / 49.66 | element 9 |
| 18 | -1114.6669 | 0.15 | air |  |
| 19 | 212.9899 | 4.8 | 1.80518 / 25.43 | element 10 |
| 20 | -26.4438 | 2.763 | air | asphere |
| 21 | -17.8873 | 1.2 | 1.7725 / 49.66 | element 11 |
| 22 | 1429.9313 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 16 | -2.1531 | -8.2929E-05 | 1.1896E-07 |
| 20 | -1.5014 | -4.697E-05 | -2.7569E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
