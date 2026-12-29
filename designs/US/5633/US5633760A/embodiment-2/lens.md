# Zoom lens, 7 elements, 28.142 to 52.618 mm, f/4 to 7.6

- lens: US5633760A/embodiment-2
- source: US5633760A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.142 to 52.618
- f_number: 4 to 7.6
- half_field_deg: 38.25 to 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.142 to 52.618 mm at f/4 to 7.6, with a half field of 38.25 to 22.9
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.1417 | 4 | 38.25 | 12.5211 | 6.807137 |
| 2 | 39.3072 | not given | not given | 6.9297 | 19.789793 |
| 3 | 52.6176 | 7.6 | 22.9 | 3.3648 | 35.266215 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.8049 | 1.507 | 1.7424 / 49.4 | element 1 |
| 2 | 50.0399 | 4.772 | air | asphere |
| 3 | 21.5032 | 2.6372 | 1.62588 / 35.7 | element 2 |
| 4 | -31.7347 | 0.7535 | air |  |
| 5 | -14.5895 | 3.2023 | 1.72342 / 37.9 | element 3 |
| 6 | 12.3597 | 2.7628 | 1.56883 / 56.1 | element 4 |
| 7 | -20.3652 | 0.1256 | air |  |
| 8 | 35.6224 | 2.386 | 1.48749 / 70.5 | element 5 |
| 9 | -16.7245 | 1.4711 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -30.6156 | 3.3907 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -20.5974 | 4.6465 | air |  |
| 13 | -10.4052 | 1.2558 | 1.6516 / 58.5 | element 7 |
| 14 | -76.0143 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.23 | 3.604E-05 | -1.794E-07 | 3.413E-09 | -3.461E-11 |
| 11 | 0.63 | 3.473E-05 | 2.788E-07 | -2.603E-09 | 4.453E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.1417 | mm | 0.113 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 39.3072 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 52.6176 | mm | 0.21 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
