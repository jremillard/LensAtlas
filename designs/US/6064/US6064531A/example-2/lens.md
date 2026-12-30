# Zoom lens, 5 elements, 36.166 to 67.496 mm, f/4.662 to 7.041

- lens: US6064531A/example-2
- source: US6064531A
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.166 to 67.496
- f_number: 4.662 to 7.041
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 36.166 to 67.496 mm at f/4.662 to 7.041. The table gives 2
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

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 36.166 | 4.662 | not given | 3.19434 | 10.83792 | 11.864502 |
| 2 | 67.496 | 7.041 | not given | 11.97963 | 2 | 36.679665 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.7086 | 2.6 | 1.72916 / 54.68 | element 1 |
| 2 | 38.5965 | 1.6368 | 1.84666 / 23.78 | element 2 |
| 3 | 21.3065 | d3 | air |  |
| 4 | infinity | 3.4559 | air | stop |
| 5 | -7.0618 | 1.3249 | 1.58423 / 30.49 | element 3 |
| 6 | -9.848 | 0.1 | air |  |
| 7 | -94.0367 | 3.5 | 1.52542 / 55.78 | element 4 |
| 8 | -9.7318 | d8 | air | asphere |
| 9 | -14.7512 | 1.9 | 1.52542 / 55.78 | element 5, asphere |
| 10 | 455.8349 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.1626E-04 | 1.1199E-06 | -1.8065E-08 | 4.5837E-10 |
| 9 | 0 | 7.4813E-05 | 5.3824E-07 | -7.3038E-09 | 3.5522E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.166 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.865 | mm | 0.0475 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 67.496 | mm | 0.27 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.682 | mm | 0.147 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: r10 is printed as -455.8349. With 455.8349 both printed focal lengths and both
  printed back focal lengths fB follow exactly.
