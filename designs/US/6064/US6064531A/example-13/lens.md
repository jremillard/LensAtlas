# Zoom lens, 7 elements, 27.9 to 72.4 mm, f/4.66 to 10.2

- lens: US6064531A/example-13
- source: US6064531A
- example: Example 13, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 27.9 to 72.4
- f_number: 4.66 to 10.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 27.9 to 72.4 mm at f/4.66 to 10.2. The table gives 2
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

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 27.9 | 4.66 | not given | 2.13 | 7.891 | 6.237258 |
| 2 | 72.4 | 10.2 | not given | 10.348 | 1.109 | 37.41392 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.517 | 2.649 | 1.72 / 43.71 | element 1 |
| 2 | 37.286 | 1.16 | air |  |
| 3 | 44.419 | 1 | 1.84666 / 23.78 | element 2 |
| 4 | 16.809 | d4 | air |  |
| 5 | infinity | 0.641 | air | stop |
| 6 | -10.337 | 1.385 | 1.755 / 52.32 | element 3 |
| 7 | -29.356 | 0.154 | air |  |
| 8 | 19.843 | 2.48 | 1.48749 / 70.23 | element 4 |
| 9 | -19.843 | 0.453 | air |  |
| 10 | -76.923 | 2.814 | 1.56384 / 60.7 | element 5, asphere |
| 11 | -11.058 | d11 | air |  |
| 12 | -13.957 | 2.624 | 1.72151 / 29.24 | element 6, asphere |
| 13 | -12.361 | 1.462 | air |  |
| 14 | -9.785 | 1.4 | 1.6968 / 55.53 | element 7 |
| 15 | -250 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.324 | -2.9471E-04 | 1.5965E-06 | -2.3751E-07 | 1.1018E-08 |
| 12 | -0.6991 | 9.9874E-05 | 7.3384E-07 | -1.1891E-08 | 1.5639E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.9 | mm | 0.112 | printed | lens table of Example 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.241 | mm | 0.025 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 72.4 | mm | 0.29 | printed | lens table of Example 13 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.435 | mm | 0.15 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
