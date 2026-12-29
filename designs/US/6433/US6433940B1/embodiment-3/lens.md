# Zoom lens, 11 elements, 39.319 to 164.382 mm, f/4.96 to 13.07

- lens: US6433940B1/embodiment-3
- source: US6433940B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.319 to 164.382
- f_number: 4.96 to 13.07
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 11 elements
and 2 aspheric surfaces. The focal length is 39.319 to 164.382 mm at f/4.96 to 13.07. The table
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.3194 | 4.96 | not given | 3.67961 | 12.41653 | 8.28699 |
| 2 | 80.13121 | 8.1 | not given | 12.53299 | 5.81695 | 30.86803 |
| 3 | 164.38211 | 13.07 | not given | 19.66716 | 1.3335 | 73.06844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.1894 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -54.2948 | 0.2 | air |  |
| 3 | 25.5904 | 2.4505 | 1.497 / 81.54 | element 2 |
| 4 | -130.0396 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -16.8396 | 1 | 1.7725 / 49.6 | element 3 |
| 7 | 8.7377 | 3.3498 | 1.69895 / 30.13 | element 4 |
| 8 | -74.7437 | 0.2 | air |  |
| 9 | 29.0957 | 3.1237 | 1.58913 / 61.28 | element 5 |
| 10 | -19.2788 | 0.7122 | air | asphere |
| 11 | -26.7824 | 1 | 1.80518 / 25.42 | element 6 |
| 12 | 26.7824 | 3.63 | 1.6968 / 55.53 | element 7 |
| 13 | -14.7035 | d13 | air |  |
| 14 | -38.5269 | 0.25 | 1.53416 / 40.99 | element 8, asphere |
| 15 | -47.6601 | 1.3 | 1.7725 / 49.6 | element 9 |
| 16 | 47.6601 | 0.1 | air |  |
| 17 | 33.77 | 3.559 | 1.80518 / 25.42 | element 10 |
| 18 | -183.6194 | 4.5556 | air |  |
| 19 | -14.6445 | 1.5 | 1.6968 / 55.53 | element 11 |
| 20 | -471.5265 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.0859 | 7.1654E-05 | 2.9034E-07 | -2.2409E-09 | -1.9366E-10 |
| 14 | -5.0472 | 3.2262E-05 | 9.5888E-08 | -1.3521E-09 | 1.507E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3194 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 80.13121 | mm | 0.321 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 164.38211 | mm | 0.658 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
