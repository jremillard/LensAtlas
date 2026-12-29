# Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.8

- lens: US6072637A/embodiment-4
- source: US6072637A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 178
- f_number: 4.12 to 9.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 6
aspheric surfaces. The focal length is 39.1 to 178 mm at f/4.12 to 9.8. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.12 | not given | 4.442 | 7 | 24.189 | 6.424992 |
| 2 | 87.3 | 7 | not given | 20.099 | 5.2 | 10.333 | 38.348278 |
| 3 | 178 | 9.8 | not given | 31.631 | 1.5 | 2.5 | 87.588781 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.989 | 1.6 | 1.84666 / 23.82 | element 1 |
| 2 | 25.22 | 0.7 | air | asphere |
| 3 | 27.548 | 5 | 1.5168 / 64.2 | element 2 |
| 4 | 957.258 | d4 | air |  |
| 5 | -49.231 | 1.4 | 1.805 / 40.97 | element 3, asphere |
| 6 | 13.245 | 0.5 | air |  |
| 7 | 13.812 | 4.5 | 1.78472 / 25.75 | element 4 |
| 8 | 147.273 | d8 | air | asphere |
| 9 | infinity | 11 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 24.323 | 1.735 | 1.84666 / 23.82 | element 5 |
| 13 | 14.525 | 0.3 | air |  |
| 14 | 14.914 | 4.7 | 1.51728 / 69.43 | element 6 |
| 15 | -19.925 | 0.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -42.343 | 4 | 1.84666 / 23.82 | element 7, asphere |
| 18 | -23.268 | 3.6 | air | asphere |
| 19 | -14.642 | 1.302 | 1.67003 / 47.15 | element 8 |
| 20 | 145.338 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -7.3453E-07 | 4.1169E-09 | -6.7955E-11 | 3.7799E-13 | -8.3384E-16 |
| 5 | 0 | 1.5343E-05 | 7.7008E-08 | 6.0256E-11 | -2.8371E-12 | -2.7882E-15 |
| 8 | 0 | 3.0088E-05 | 1.1694E-07 | 2.7404E-09 | -1.2391E-11 | -1.198E-13 |
| 15 | 0 | 4.2446E-06 | 6.7465E-07 | -1.8019E-08 | 2.0833E-10 | -2.1206E-13 |
| 17 | 0 | -2.4741E-06 | -8.3493E-08 | 5.5732E-09 | -2.5775E-11 | -1.131E-15 |
| 18 | 0 | -1.595E-05 | -1.193E-07 | 2.1416E-09 | 1.5488E-11 | -1.3287E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 178 | mm | 0.712 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
