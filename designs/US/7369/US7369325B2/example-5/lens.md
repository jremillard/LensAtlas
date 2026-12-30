# Zoom lens, 11 elements, 6.78 to 64 mm, f/2.8 to 4.8

- lens: US7369325B2/example-5
- source: US7369325B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.78 to 64
- f_number: 2.8 to 4.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens system". It has 11
elements and 2 aspheric surfaces. The focal length is 6.78 to 64 mm at f/2.8 to 4.8. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.78 | 2.8 | not given | 1.3689 | 20.74528 | 6.62965 | 1.44574 | 2.711583 |
| 2 | 32 | not given | not given | 25.19752 | 5.28682 | 10.39618 | 4.94473 | 2.711226 |
| 3 | 64 | 4.8 | not given | 29.72851 | 0.82364 | 21.82119 | 0.73813 | 2.710621 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.3046 | 1.2 | 1.94595 / 17.98 | element 1 |
| 2 | 39.4002 | 0.6 | air |  |
| 3 | 37.6247 | 3.6 | 1.433852 / 95.25 | element 2 |
| 4 | -129.9339 | 0.1 | air |  |
| 5 | 40.4267 | 2.5 | 1.79504 / 28.56 | element 3 |
| 6 | 222.2431 | d6 | air |  |
| 7 | 300.6396 | 1 | 1.76684 / 46.83 | element 4 |
| 8 | 6.7469 | 2.5 | air | asphere |
| 9 | -15.8263 | 1 | 1.816 / 46.63 | element 5 |
| 10 | 148.8853 | 0.3 | air |  |
| 11 | 17.4512 | 2 | 1.808095 / 22.76 | element 6 |
| 12 | -72.2994 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 13.2112 | 2.1 | 1.58313 / 59.56 | element 7, asphere |
| 15 | -23.8964 | 0.1 | air |  |
| 16 | 5.7501 | 2.8 | 1.49782 / 82.56 | element 8 |
| 17 | 33.7455 | 1 | 1.85026 / 32.35 | element 9 |
| 18 | 5.0095 | 1.1 | air |  |
| 19 | -199.5773 | 1.7 | 1.49782 / 82.56 | element 10 |
| 20 | -16.5396 | d20 | air |  |
| 21 | 11.8839 | 1.7 | 1.49782 / 82.56 | element 11 |
| 22 | 36.0583 | d22 | air |  |
| 23 | infinity | 1.65 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 8 | -0.0503 | 3.7543E-07 | 6.1721E-10 |
| 14 | -2.5496 | -3.7369E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.78 | mm | 0.0271 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 32 | mm | 0.128 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
