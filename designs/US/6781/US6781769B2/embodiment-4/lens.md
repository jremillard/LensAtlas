# Zoom lens, 6 elements, 28.84 to 77.6 mm

- lens: US6781769B2/embodiment-4
- source: US6781769B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 77.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Small-sized three-unit zoom lens". It has 6
elements and 5 aspheric surfaces. The focal length is 28.84 to 77.6 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 28.84 | not given | not given | 2.43 | 10.17 | 6.597584 |
| 2 | 52.9 | not given | not given | 3.5 | 4.28 | 27.933834 |
| 3 | 77.6 | not given | not given | 2.61 | 2 | 50.250947 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.5 | 2 | 1.58423 / 30.49 | element 1 |
| 2 | -25.285 | d2 | air | asphere |
| 3 | -18.448 | 2 | 1.58423 / 30.49 | element 2, asphere |
| 4 | -24.63 | 0.97 | air | asphere |
| 5 | 170.848 | 1 | 1.834 / 37.16 | element 3 |
| 6 | 19.556 | 5 | 1.51633 / 64.14 | element 4 |
| 7 | -8.957 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -41.714 | 2.53 | 1.58423 / 30.49 | element 5, asphere |
| 10 | -28.435 | 4.42 | air | asphere |
| 11 | -9 | 1.4 | 1.741 / 52.64 | element 6 |
| 12 | -38.64 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.8444E-05 | -7.1995E-07 | 5.249E-09 | -1.2243E-11 |
| 3 | 0 | -1.8594E-04 | -3.7422E-06 | 2.698E-07 | -4.0279E-09 |
| 4 | 0 | 9.4129E-05 | 1.0181E-06 | 2.0548E-07 | -7.8191E-10 |
| 9 | 0 | 1.1551E-04 | 2.5649E-06 | -5.638E-08 | 5.3148E-10 |
| 10 | 0 | -7.7298E-06 | 2.6164E-06 | -5.9295E-08 | 3.9279E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 52.9 | mm | 0.212 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
