# Zoom lens, 6 elements, 30.5 to 87 mm, f/4.26 to 12.1

- lens: US6411443B1/embodiment-1
- source: US6411443B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.5 to 87
- f_number: 4.26 to 12.1
- half_field_deg: 28.8 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 2 aspheric surfaces. The focal length is 30.5 to 87 mm at f/4.26 to 12.1, with a half field of
28.8 to 11.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 30.5 | 4.26 | 28.8 | 0.255 | 2.533 | 11.849 | 7.003 |
| 2 | 50 | 6.97 | 18.8 | 3.818 | 5.007 | 5.812 | 22.483 |
| 3 | 87 | 12.1 | 11.1 | 5.665 | 7.971 | 1 | 49.976 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.415 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 147.224 | 0.1 | air |  |
| 3 | 25.297 | 3.469 | 1.55963 / 61.17 | element 2 |
| 4 | -68.702 | d4 | air |  |
| 5 | 17.24 | 2.693 | 1.84666 / 23.78 | element 3 |
| 6 | 35.617 | 3.19 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -12.397 | 2.166 | 1.84666 / 23.78 | element 4 |
| 9 | -22.647 | 0.905 | air |  |
| 10 | 44.141 | 3.249 | 1.52542 / 55.78 | element 5 |
| 11 | -13.534 | d11 | air | asphere |
| 12 | -12.025 | 1.5 | 1.52542 / 55.78 | element 6, asphere |
| 13 | 73.816 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 1.29274E-04 | 1.10773E-07 | 8.7809E-09 | 1.04715E-10 |
| 12 | -0.6189 | 7.01015E-05 | -2.35355E-07 | 4.25966E-09 | -4.07875E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.5 | mm | 0.122 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
