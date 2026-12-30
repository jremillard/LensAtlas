# Optical disc lens or collimator, 5 elements, 39.199 to 79.774 mm, f/4.66 to 9.48

- lens: US6195210B1/embodiment-7
- source: US6195210B1
- example: Embodiment 7, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.199 to 79.774
- f_number: 4.66 to 9.48
- half_field_deg: 0.69
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Image pickup lens
system and camera equipped with the same". It has 5 elements and 2 aspheric surfaces. The focal
length is 39.199 to 79.774 mm at f/4.66 to 9.48, with a half field of 0.69 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.199 | 4.66 | 0.688 | 10.67 | 10.17699 |
| 2 | 58.21 | 6.92 | not given | 4.76 | 28.688701 |
| 3 | 79.774 | 9.48 | not given | 1.46 | 49.713864 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.947 | 1.27 | 1.49241 / 57.66 | element 1 |
| 2 | 33.707 | 1.29 | air | asphere |
| 3 | 409.141 | 1.18 | 1.58144 / 40.75 | element 2 |
| 4 | 10.281 | 11.97 | 1.51823 / 58.9 | element 3 |
| 5 | -12.888 | 0.66 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -58.864 | 2.19 | 1.52542 / 55.78 | element 4, asphere |
| 8 | -48.058 | 6.83 | air |  |
| 9 | -9.816 | 2.02 | 1.52542 / 55.78 | element 5 |
| 10 | -42.163 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 14.23 | 7.46113E-05 | -1.66325E-08 | 2.53796E-08 | -1.67279E-10 |
| 7 | 49.185 | 9.28059E-05 | 3.32555E-07 | 1.17637E-08 | -4.13144E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.199 | mm | 0.157 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 58.21 | mm | 0.233 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 79.774 | mm | 0.319 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
