# Zoom lens, 6 elements, 20.3 to 58.8 mm, f/4.65 to 8.07

- lens: US5793532A/example-5
- source: US5793532A
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.3 to 58.8
- f_number: 4.65 to 8.07
- half_field_deg: 40.5 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 20.3 to 58.8 mm at f/4.65 to 8.07, with a half field of 40.5
to 16.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 20.3 | 4.65 | 40.5 | 6.6945 | 5.9273 | 12.2306 | 4.995797 |
| 2 | 34.6 | 6 | 26.9 | 4.523 | 5.7507 | 5.87 | 21.956115 |
| 3 | 58.8 | 8.07 | 16.5 | 2.8691 | 3.1263 | 2 | 49.281969 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.1707 | 1.32 | 1.6968 / 55.53 | element 1 |
| 2 | 12.5201 | d2 | air | asphere |
| 3 | 12.7367 | 4.3 | 1.60342 / 38.01 | element 2 |
| 4 | 1095.7828 | d4 | air |  |
| 5 | -13.769 | 1.25 | 1.84666 / 23.78 | element 3, asphere |
| 6 | -37.2492 | 1.328 | air |  |
| 7 | 27.9939 | 3.5 | 1.48749 / 70.21 | element 4 |
| 8 | -9.5079 | 0.8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -30.8511 | 3.5 | 1.60562 / 43.72 | element 5 |
| 11 | -12.1721 | 2.923 | air |  |
| 12 | -9.6883 | 1.8 | 1.6968 / 55.53 | element 6, asphere |
| 13 | -1000 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.5111E-06 | -1.4483E-07 | 5.6684E-10 | -1.8918E-11 |
| 5 | 0 | -1.5931E-04 | -3.298E-07 | -6.7818E-08 | 1.8924E-09 |
| 8 | 0 | 1.1806E-04 | 1.0026E-06 | 1.9414E-08 | 1.4525E-10 |
| 12 | 0 | 5.1406E-05 | -3.2953E-08 | 2.6986E-09 | 7.4521E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.3 | mm | 0.0812 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 34.6 | mm | 0.138 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
