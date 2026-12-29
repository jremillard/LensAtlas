# Zoom lens, 11 elements, 5.1 to 48.7 mm, f/2.8 to 4.1

- lens: US6101043A/example-8
- source: US6101043A
- example: Example 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.7
- f_number: 2.8 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 6
aspheric surfaces. The focal length is 5.1 to 48.7 mm at f/2.8 to 4.1. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.8 | not given | 0.5 | 12.294 | 5.668 | 1.164 | 2.283128 |
| 2 | 16 | 3.6 | not given | 13.189 | 5.109 | 1.785 | 5.047 | 2.280657 |
| 3 | 48.7 | 4.1 | not given | 22.883 | 0.5 | 0.2 | 6.632 | 2.300713 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.531 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 24.327 | 2.746 | 1.4931 / 83.58 | element 2 |
| 3 | -368.533 | 0.1 | air |  |
| 4 | 22.561 | 1.895 | 1.48749 / 70.44 | element 3 |
| 5 | 55.959 | d5 | air |  |
| 6 | 58.967 | 0.7 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 7.392 | 4.083 | air | asphere |
| 8 | -8.182 | 0.6 | 1.7725 / 49.77 | element 5 |
| 9 | 10.789 | 1.18 | 1.84666 / 23.82 | element 6 |
| 10 | -29.369 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 5.894 | 1.873 | 1.60647 / 58.56 | element 7, asphere |
| 13 | -291.584 | 0.1 | air | asphere |
| 14 | 9.11 | 0.5 | 1.84666 / 23.82 | element 8 |
| 15 | 5.333 | d15 | air |  |
| 16 | 5.057 | 2.915 | 1.48749 / 70.44 | element 9 |
| 17 | -20.386 | 0.1 | air |  |
| 18 | 7.187 | 0.72 | 1.84722 / 40.27 | element 10, asphere |
| 19 | 3.624 | 0.5 | air | asphere |
| 20 | 4.906 | 2.36 | 1.48749 / 70.44 | element 11 |
| 21 | 6.236 | d21 | air |  |
| 22 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.488E-04 | 6.9912E-06 | -1.2045E-07 | 0 |
| 7 | 0 | 1.9486E-04 | 1.6546E-05 | 6.8213E-07 | 0 |
| 12 | 0 | -6.3905E-04 | -2.0691E-05 | 3.8158E-08 | -1.6639E-07 |
| 13 | 0 | -2.8812E-04 | -6.9833E-06 | -1.3085E-06 | -9.5789E-08 |
| 18 | 0 | -4.7322E-03 | 1.7987E-04 | -1.0821E-05 | 2.8645E-07 |
| 19 | 0 | -5.3795E-03 | 2.0587E-04 | -1.4591E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
