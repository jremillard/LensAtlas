# Zoom lens, 6 elements, 7.81 to 23.4 mm, f/2.7 to 5

- lens: US6943962B2/example-1
- source: US6943962B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.81 to 23.4
- f_number: 2.7 to 5
- half_field_deg: 29.6 to 10.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 7.81 to 23.4 mm at f/2.7 to 5, with a half field of 29.6 to
10.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7.81 | 2.7 | 29.6 | 17.15 | 7.28 | 4.75 | 1.005758 |
| 2 | 15.1 | not given | not given | 6.5 | 17.69 | 2.96 | 1.016637 |
| 3 | 23.4 | 5 | 10.75 | 2.06 | 27.24 | 2.03 | 1.026053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.198 | 1.6 | 1.6779 / 55.3 | element 1 |
| 2 | 5.982 | 2.36 | air | asphere |
| 3 | 9.877 | 2 | 1.76182 / 26.5 | element 2 |
| 4 | 19.324 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 5.586 | 2.6 | 1.79952 / 42.2 | element 3, asphere |
| 7 | 34.673 | 0.6 | 1.80518 / 25.4 | element 4 |
| 8 | 4.891 | 0.97 | air |  |
| 9 | 20.557 | 1.8 | 1.6779 / 55.3 | element 5 |
| 10 | -20.202 | d10 | air |  |
| 11 | 18.456 | 2 | 1.48749 / 70.2 | element 6 |
| 12 | -77.864 | d12 | air |  |
| 13 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.21666 | 3.53675E-04 | 2.28576E-06 | -2.4625E-08 |
| 6 | -0.272685 | -5.69472E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.81 | mm | 0.0312 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15.1 | mm | 0.0604 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 23.4 | mm | 0.0936 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
