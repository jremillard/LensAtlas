# Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.68 to 5.77

- lens: US6025961A/embodiment-7
- source: US6025961A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 20.9
- f_number: 3.68 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having two lens units". It has 5
elements and 2 aspheric surfaces. The focal length is 7.2 to 20.9 mm at f/3.68 to 5.77. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.68 | not given | 21.334 | 3 | 9.50353 |
| 2 | 12.3 | 4.45 | not given | 10.099 | 8.582 | 9.504796 |
| 3 | 20.9 | 5.77 | not given | 3.5 | 18.083 | 9.496181 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.731 | 1.614 | 1.76743 / 49.48 | element 1, asphere |
| 2 | 6.153 | 2.888 | air |  |
| 3 | 8.373 | 2.279 | 1.80518 / 25.46 | element 2 |
| 4 | 11.498 | d4 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | 7.178 | 3.17 | 1.48749 / 70.44 | element 3 |
| 7 | -53.943 | 2.203 | air |  |
| 8 | -63.188 | 2.041 | 1.84506 / 23.66 | element 4, asphere |
| 9 | 27.663 | 1.109 | air |  |
| 10 | 94.851 | 2.229 | 1.51823 / 58.96 | element 5 |
| 11 | -14.7 | d11 | air |  |
| 12 | infinity | 4 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.0114E-04 | 1.1364E-06 | 9.4656E-09 | -4.1171E-10 | 2.8296E-12 |
| 8 | 0 | -4.9107E-04 | -7.1753E-06 | -1.9145E-07 | -5.3207E-10 | -1.4842E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.0836 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
