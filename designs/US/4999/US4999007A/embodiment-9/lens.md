# Zoom lens, 4 elements, 7 to 14 mm, f/2.8 to 3.09

- lens: US4999007A/embodiment-9
- source: US4999007A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 14
- f_number: 2.8 to 3.09
- half_field_deg: 29.75 to 15.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 4 elements
and 2 aspheric surfaces. The focal length is 7 to 14 mm at f/2.8 to 3.09, with a half field of 29.75
to 15.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d4 | d5 | d9 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 29.75 | 47.256 | 1 | 4.329 | 14.511845 |
| 2 | 10 | not given | not given | 23.136 | 1.866 | 3.082 | 15.759111 |
| 3 | 14 | 3.09 | 15.95 | 5.647 | 0.775 | 1 | 17.840795 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.7703 | 1 | 1.6968 / 56.49 | element 1, asphere |
| 2 | 20.9675 | d2 | air |  |
| 3 | 14.685 | 1.6489 | 1.71736 / 29.51 | element 2 |
| 4 | 94.4622 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -5.8073 | 1.1163 | 1.78472 / 25.68 | element 3 |
| 7 | -92.4892 | 0.2236 | air |  |
| 8 | 27.8641 | 2 | 1.7865 / 50 | element 4 |
| 9 | -6.5513 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.5175E-06 | 9.2098E-09 | -2.0519E-11 |
| 9 | 0 | 5.0419E-04 | -2.4167E-06 | 6.1558E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 14 | mm | 0.056 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
