# Zoom lens, 8 elements, 27.8 to 72.6 mm, f/4.53 to 9.86

- lens: US6064531A/example-11
- source: US6064531A
- example: Example 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 27.8 to 72.6
- f_number: 4.53 to 9.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 27.8 to 72.6 mm at f/4.53 to 9.86. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d15 |
|---|---|---|---|---|---|---|
| 1 | 27.8 | 4.53 | not given | 1.464 | 8.768 | 7.296188 |
| 2 | 72.6 | 9.86 | not given | 9.421 | 1 | 41.072363 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.001 | 3.19 | 1.54814 / 45.79 | element 1 |
| 2 | 34.01 | 1.123 | air |  |
| 3 | 73.387 | 1 | 1.84666 / 23.78 | element 2 |
| 4 | 24.053 | d4 | air |  |
| 5 | infinity | 0.786 | air | stop |
| 6 | -11.357 | 1 | 1.72916 / 54.68 | element 3 |
| 7 | -32.139 | 0.2 | air |  |
| 8 | 22.892 | 1 | 1.84666 / 23.78 | element 4 |
| 9 | 14.691 | 2.668 | 1.58313 / 59.38 | element 5 |
| 10 | -9.829 | 1.384 | air | asphere |
| 11 | -8.229 | 2.288 | 1.69895 / 30.13 | element 6 |
| 12 | -7.828 | d12 | air |  |
| 13 | -10.639 | 0.35 | 1.52288 / 52.5 | element 7, asphere |
| 14 | -13.278 | 1.5 | 1.48749 / 70.23 | element 8 |
| 15 | 57.842 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -1.61115 | 2.07866E-04 | -4.64123E-06 | 1.09961E-06 | -4.0948E-08 |
| 13 | -0.57518 | 1.51294E-04 | -1.4708E-09 | 2.22744E-09 | -4.06807E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.8 | mm | 0.111 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.298 | mm | 0.0292 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 72.6 | mm | 0.29 | printed | lens table of Example 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.087 | mm | 0.164 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
