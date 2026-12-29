# Zoom lens, 10 elements, 3.5 to 28 mm, f/1.8 to 2.63

- lens: US5572277A/example-5
- source: US5572277A
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 28
- f_number: 1.8 to 2.63
- half_field_deg: 34 to 4.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 2
aspheric surfaces. The focal length is 3.5 to 28 mm at f/1.8 to 2.63, with a half field of 34 to 4.8
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.5 | 1.8 | 34 | 0.6 | 5.9 | 5.002 | 0.8 | 1.54 | 1.27054 |
| 2 | 9.63 | 2.35 | 13.8 | 9.95 | 3.557 | 2.5 | 1.796 | 3.046 | 1.270413 |
| 3 | 28 | 2.63 | 4.8 | 17.167 | 1.8 | 1.5 | 3.914 | 1.928 | 1.269875 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.6886 | 1.0005 | 1.80518 / 25.43 | element 1 |
| 2 | 18.3787 | 4.0514 | 1.6968 / 55.52 | element 2 |
| 3 | 149.9834 | 0.15 | air |  |
| 4 | 20.6667 | 2.6369 | 1.6968 / 55.52 | element 3 |
| 5 | 57.7017 | d5 | air |  |
| 6 | 19.2501 | 0.7 | 1.72916 / 54.68 | element 4 |
| 7 | 3.5182 | 2.3195 | air |  |
| 8 | -13.1876 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 4.7252 | 1.7239 | 1.84666 / 23.78 | element 6 |
| 10 | 9.8267 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.2803 | 1.6927 | 1.66524 / 55.1 | element 7, asphere |
| 13 | 30.8941 | 0.15 | air |  |
| 14 | 10.0308 | 0.75 | 1.84666 / 23.78 | element 8 |
| 15 | 4.9438 | 3.5268 | 1.48749 / 70.2 | element 9 |
| 16 | -9.8396 | d16 | air |  |
| 17 | 8.048 | 1 | 1.51633 / 64.15 | element 10, asphere |
| 18 | 13.3792 | d18 | air |  |
| 19 | infinity | 1.6 | 1.5242 / 70.2 |  |
| 20 | infinity | 2.9 | 1.54771 / 62.83 |  |
| 21 | infinity | 1.2 | air |  |
| 22 | infinity | 0.75 | 1.48749 / 70.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.5526E-04 | -5.1982E-06 | -1.3089E-07 |
| 17 | 0 | -7.6985E-04 | -1.2041E-05 | 3.4895E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.27 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9.63 | mm | 0.0385 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.27 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.27 | mm | 0.014 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
