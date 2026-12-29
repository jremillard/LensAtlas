# Zoom lens, 10 elements, 5.505 to 15.745 mm, f/2.79 to 4.11

- lens: US6185048B1/example-7
- source: US6185048B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.505 to 15.745
- f_number: 2.79 to 4.11
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
one aspheric surface. The focal length is 5.505 to 15.745 mm at f/2.79 to 4.11. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.505 | 2.792 | not given | 0.9695 | 6.7009 | 4.893 | 2.4323 | 5.186736 |
| 2 | 9.536 | 3.216 | not given | 4.452 | 3.2199 | 3.4069 | 3.4685 | 5.635331 |
| 3 | 15.745 | 4.113 | not given | 6.3793 | 1.3 | 0.936 | 5.37 | 6.203698 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.5411 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 39.3312 | 3.9807 | 1.48749 / 70.23 | element 2 |
| 3 | -56.8902 | 0.18 | air |  |
| 4 | 14.726 | 3.2694 | 1.6968 / 55.53 | element 3 |
| 5 | 62.121 | d5 | air |  |
| 6 | 74.5065 | 0.84 | 1.7725 / 49.6 | element 4 |
| 7 | 5.5423 | 2.9761 | air |  |
| 8 | -9.7293 | 0.84 | 1.48749 / 70.21 | element 5 |
| 9 | 11.8229 | 1.8 | 1.84666 / 23.78 | element 6 |
| 10 | -139.7255 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 11.6742 | 1.9422 | 1.58913 / 61.18 | element 7, asphere |
| 13 | -23.09 | 0.15 | air |  |
| 14 | 8.6783 | 2.6167 | 1.72916 / 54.68 | element 8 |
| 15 | -12.4135 | 0.3 | air |  |
| 16 | 26.9742 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 4.2272 | d17 | air |  |
| 18 | 9.6808 | 1.613 | 1.72916 / 54.68 | element 10 |
| 19 | 32.9326 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.2184 | -9.0556E-04 | -2.5457E-05 | 1.4387E-06 | -9.7103E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.505 | mm | 0.022 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 9.536 | mm | 0.0381 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 15.745 | mm | 0.063 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
