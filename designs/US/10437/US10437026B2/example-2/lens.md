# Zoom lens, 12 elements, 18.5 to 53.6 mm, f/3.6 to 5.8

- lens: US10437026B2/example-2
- source: US10437026B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.6
- f_number: 3.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for zooming the zoom lens system". It has 12 elements and one aspheric surface. The focal length is
18.5 to 53.6 mm at f/3.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | not given | 29.39 | 1.59 | 14.78 | 38.853887 |
| 2 | 35 | 4.4 | not given | 8.52 | 7.6 | 8.77 | 52.645382 |
| 3 | 53.6 | 5.8 | not given | 1.7 | 12.18 | 4.19 | 68.684452 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.595 | 1.9 | 1.5168 / 64.12 | element 1 |
| 2 | 16.6 | 0.15 | 1.5539 / 38.09 | element 2 |
| 3 | 13.845 | 10.7 | air | asphere |
| 4 | -87.169 | 1.4 | 1.5168 / 64.12 | element 3 |
| 5 | 65 | 0.1 | air |  |
| 6 | 34.878 | 2.8 | 1.8467 / 23.78 | element 4 |
| 7 | 60.763 | d7 | air |  |
| 8 | 48.8 | 1 | 1.6889 / 31.06 | element 5 |
| 9 | 16.779 | 4 | 1.5168 / 64.12 | element 6 |
| 10 | -69.242 | 0.1 | air |  |
| 11 | 21.789 | 2.5 | 1.4875 / 70.45 | element 7 |
| 12 | -183.971 | d12 | air |  |
| 13 | infinity | 3.8 | air | stop |
| 14 | -46.101 | 2.1 | 1.8052 / 25.43 | element 8 |
| 15 | -13.882 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 58.127 | d16 | air |  |
| 17 | -113.509 | 2.2 | 1.7725 / 49.61 | element 10 |
| 18 | -25.375 | 0.1 | air |  |
| 19 | 62.209 | 4.3 | 1.5182 / 58.89 | element 11 |
| 20 | -17.5 | 1 | 1.8052 / 25.43 | element 12 |
| 21 | -80.164 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.242E-05 | 1.02E-08 | 1.0764E-10 | 6.2354E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.85 | mm | 0.155 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.64 | mm | 0.211 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 53.6 | mm | 0.214 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.7 | mm | 0.275 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3: the patent prints κ = 0 in a formula with the root of 1 - κ h²/r², where a sphere has κ
  = 1. That is a parabola, K = -1. This file had K = 0 before. With K = -1 the blur on the axis is
  about 13 times smaller, and over the field about 9 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Conic of surface 3: the table prints 1 for the conical coefficient, which would be a sphere (K =
  0) in the equation of the patent. With it the lens is far from sharp at the long focal lengths.
  With K = -1 all positions are sharp. Example 11, whose surface 3 is alike, prints 0, which is K =
  -1.
