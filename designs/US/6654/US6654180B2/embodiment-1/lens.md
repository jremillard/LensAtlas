# Zoom lens, 5 elements, 9.16 to 16.9 mm, f/3.3 to 4.3

- lens: US6654180B2/embodiment-1
- source: US6654180B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.16 to 16.9
- f_number: 3.3 to 4.3
- half_field_deg: 27.65 to 15.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 5
elements and 3 aspheric surfaces. The focal length is 9.16 to 16.9 mm at f/3.3 to 4.3, with a half
field of 27.65 to 15.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 9.16 | 3.3 | 27.65 | 12.753 | 9.856 | 0.00126255 |
| 2 | 12.45 | not given | not given | 7.081 | 12.212 | 0.0027299 |
| 3 | 16.9 | 4.3 | 15.85 | 2.934 | 15.393 | 0.003801418 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.9654 | 1 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 6.4201 | 2.219 | air |  |
| 3 | 8.6559 | 2.002 | 1.80519 / 25.4 | element 2 |
| 4 | 14.6554 | d4 | air |  |
| 5 | infinity | 0.45 | air | stop |
| 6 | 5.4696 | 2.36 | 1.69078 / 53 | element 3, asphere |
| 7 | -29.7518 | 0.52 | air | asphere |
| 8 | 10.012 | 0.52 | 1.84667 / 23.8 | element 4 |
| 9 | 4.2552 | 3.669 | air |  |
| 10 | 19.8824 | 1.27 | 1.48749 / 70.2 | element 5 |
| 11 | -71.0785 | d11 | air |  |
| 12 | infinity | 1.39 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.44206 | 1.07743E-04 | -6.88401E-07 | 6.22159E-08 | -8.90237E-10 |
| 6 | -1.181905 | 3.40501E-04 | -1.0488E-05 | 1.33698E-06 | -7.99645E-08 |
| 7 | -0.284026 | 2.9433E-04 | -5.32832E-06 | -8.69632E-07 | 5.11946E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.16 | mm | 0.0366 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12.45 | mm | 0.0498 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 16.9 | mm | 0.0676 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
