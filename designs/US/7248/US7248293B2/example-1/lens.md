# Zoom lens, 10 elements, 5.06 to 14.27 mm, f/2.8 to 3.7

- lens: US7248293B2/example-1
- source: US7248293B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 14.27
- f_number: 2.8 to 3.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Image-sensing apparatus having a zoom lens system
that folds an optical path". It has 10 elements and 6 aspheric surfaces. The focal length is 5.06 to
14.27 mm at f/2.8 to 3.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 2.8 | not given | 0.687 | 9.432 | 5.966 | 1.013 | 1.007715 |
| 2 | 8.86 | 3.44 | not given | 6.156 | 3.963 | 3.864 | 3.114 | 1.007216 |
| 3 | 14.27 | 3.7 | not given | 8.618 | 1.5 | 0.68 | 6.298 | 1.005936 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.746 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 11.263 | 2.5 | air |  |
| 3 | infinity | 8.83 | air |  |
| 4 | infinity | 0.31 | air |  |
| 5 | 30.752 | 2.106 | 1.713 / 53.93 | element 2 |
| 6 | -22.478 | d6 | air |  |
| 7 | -14.107 | 1.2 | 1.522 / 52.2 | element 3, asphere |
| 8 | 5.259 | 1.288 | air | asphere |
| 9 | 8.873 | 1.29 | 1.84666 / 23.82 | element 4 |
| 10 | 20.267 | d10 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | 9.5 | 1.904 | 1.7545 / 51.57 | element 5 |
| 13 | -534.205 | 0.1 | air |  |
| 14 | 6.161 | 4.853 | 1.48749 / 70.44 | element 6 |
| 15 | -9.351 | 0.01 | 1.514 / 42.83 | element 7 |
| 16 | -9.351 | 0.8 | 1.84666 / 23.82 | element 8 |
| 17 | 4.704 | 0.88 | air |  |
| 18 | 5.109 | 1.465 | 1.522 / 52.2 | element 9, asphere |
| 19 | 9.626 | d19 | air | asphere |
| 20 | 8.38 | 1.448 | 1.5251 / 56.38 | element 10, asphere |
| 21 | 86.865 | 0.9 | air | asphere |
| 22 | infinity | 1.27 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.6 | air |  |
| 24 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.7761897E-04 | 1.6277411E-05 | -5.2808932E-07 | 1.0291052E-08 |
| 8 | 0 | -8.6595067E-04 | -1.8819405E-06 | -5.8863237E-07 | -3.2014095E-09 |
| 18 | 0 | -7.8287551E-04 | 1.7275845E-04 | -4.4241975E-05 | 3.5649848E-06 |
| 19 | 0 | 1.246385E-03 | 4.5758902E-04 | -8.5119081E-05 | 6.4382229E-06 |
| 20 | 0 | 8.3904492E-04 | -1.6809388E-05 | 5.963177E-06 | 0 |
| 21 | 0 | 1.2586026E-03 | -9.5770492E-05 | 1.0617913E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.86 | mm | 0.0354 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 14.27 | mm | 0.0571 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
