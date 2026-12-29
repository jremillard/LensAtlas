# Zoom lens, 7 elements, 8.1 to 15.7 mm, f/3.6 to 4.12

- lens: US7075733B2/embodiment-1
- source: US7075733B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 15.7
- f_number: 3.6 to 4.12
- half_field_deg: 29.3 to 16.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 8.1 to 15.7 mm
at f/3.6 to 4.12, with a half field of 29.3 to 16.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 3.6 | 29.3 | 13.31 | 5 | 4.28 | 3.144568 |
| 2 | 11 | not given | not given | 7.64 | 9.25 | 3.58 | 3.140175 |
| 3 | 15.7 | 4.12 | 16.15 | 3 | 15.98 | 2.2 | 3.134556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.177 | 2.5 | 1.772499 / 49.6 | element 1 |
| 2 | 6.249 | 3.03 | air |  |
| 3 | 22.106 | 1.94 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 101.144 | d4 | air |  |
| 5 | infinity | 1.03 | air | stop |
| 6 | 6.361 | 2.79 | 1.73077 / 40.5 | element 3, asphere |
| 7 | 58.02 | 0.73 | 1.698947 / 30.1 | element 4 |
| 8 | 5.84 | 0.87 | air |  |
| 9 | 20.744 | 0.73 | 1.84666 / 23.8 | element 5 |
| 10 | 8.821 | 2.65 | 1.696797 / 55.5 | element 6 |
| 11 | -16.616 | d11 | air |  |
| 12 | 20.287 | 2.21 | 1.517417 / 52.4 | element 7 |
| 13 | -2587.247 | d13 | air |  |
| 14 | infinity | 2 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.44934E-04 | -3.31138E-07 | 1.51612E-07 | -4.67258E-10 |
| 6 | -1.65377 | 5.70807E-04 | 1.04001E-07 | 4.58874E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 15.7 | mm | 0.0628 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
