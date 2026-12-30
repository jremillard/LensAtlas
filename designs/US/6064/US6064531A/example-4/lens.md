# Zoom lens, 6 elements, 36.183 to 67.484 mm, f/4.662 to 7.041

- lens: US6064531A/example-4
- source: US6064531A
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.183 to 67.484
- f_number: 4.662 to 7.041
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 36.183 to 67.484 mm at f/4.662 to 7.041. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 36.183 | 4.662 | not given | 3.28192 | 10.71795 | 11.422205 |
| 2 | 67.484 | 7.041 | not given | 11.96239 | 2 | 35.715503 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.7652 | 2.6 | 1.72916 / 54.68 | element 1 |
| 2 | 39.0982 | 1.6368 | 1.84666 / 23.78 | element 2 |
| 3 | 21.421 | d3 | air |  |
| 4 | infinity | 2.8842 | air | stop |
| 5 | -7.5212 | 1.3226 | 1.58423 / 30.49 | element 3 |
| 6 | -9.8985 | 0.1 | air |  |
| 7 | -77.1727 | 2 | 1.60311 / 55.78 | element 4 |
| 8 | -16.2564 | 0.4 | air |  |
| 9 | -18.3334 | 2.5 | 1.52542 / 55.78 | element 5 |
| 10 | -11.8898 | d10 | air | asphere |
| 11 | -14.7576 | 1.9 | 1.52542 / 55.78 | element 6, asphere |
| 12 | 266.6584 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 9.2198E-05 | 1.7733E-07 | 4.0587E-12 | 1.1523E-10 |
| 11 | 0 | 7.5635E-05 | 4.6872E-07 | -6.3734E-09 | 3.1727E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.183 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.419 | mm | 0.0457 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 67.484 | mm | 0.27 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.711 | mm | 0.143 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: d11 is printed as 19.000. With 1.9000 both printed focal lengths and both
  printed back focal lengths fB follow.
