# Zoom lens, 8 elements, 7.46 to 36.32 mm, f/2.8

- lens: US6751030B2/example-2
- source: US6751030B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.46 to 36.32
- f_number: 2.8
- half_field_deg: 33.1 to 8.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-taking apparatus". It has
8 elements and 2 aspheric surfaces. The focal length is 7.46 to 36.32 mm at f/2.8, with a half field
of 33.1 to 8.22 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.46 | 2.8 | 33.1 | 1 | 37.42 | 6.73 | 2 | 5.374492 |
| 2 | 16.45 | 2.8 | not given | 10.93 | 14.9 | 10.17 | 4.56 | 5.372959 |
| 3 | 36.32 | 2.8 | 8.225 | 20.76 | 3.57 | 22.87 | 5.72 | 5.377988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.88 | 6 | 1.51633 / 64.1 | element 1 |
| 2 | -7025.879 | d2 | air |  |
| 3 | 54.832 | 1.3 | 1.804 / 46.6 | element 2 |
| 4 | 11.212 | 5.93 | air |  |
| 5 | -72.278 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 28.966 | 1.7 | air |  |
| 7 | 22.856 | 2.8 | 1.84666 / 23.9 | element 4 |
| 8 | 103.245 | d8 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 9.193 | 2.8 | 1.6968 / 55.5 | element 5 |
| 11 | 224.107 | 0.3 | air |  |
| 12 | 12.293 | 2.4 | 1.6935 / 53.2 | element 6, asphere |
| 13 | 26.68 | 0.7 | 1.84666 / 23.9 | element 7 |
| 14 | 6.69 | d14 | air |  |
| 15 | 20.006 | 2 | 1.8061 / 40.7 | element 8, asphere |
| 16 | 594.211 | d16 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.004853 | -1.833E-04 | -2.283E-06 | -3.066E-08 |
| 15 | 2.087 | -4.443E-05 | -2.156E-08 | -5.081E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.46 | mm | 0.0298 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 16.45 | mm | 0.0658 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 36.32 | mm | 0.145 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
