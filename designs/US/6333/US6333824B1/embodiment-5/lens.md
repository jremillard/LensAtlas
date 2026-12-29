# Zoom lens, 5 elements, 29.04 to 78.5 mm, f/4.6 to 12.5

- lens: US6333824B1/embodiment-5
- source: US6333824B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.04 to 78.5
- f_number: 4.6 to 12.5
- half_field_deg: 30.51 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system consisting of two lens
units". It has 5 elements and 2 aspheric surfaces. The focal length is 29.04 to 78.5 mm at f/4.6 to
12.5, with a half field of 30.51 to 12.4 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 29.04 | 4.6 | 30.51 | 8.6 | 9.072545 |
| 2 | 47.33 | 7.5 | 19.98 | 4 | 26.40461 |
| 3 | 78.5 | 12.5 | 12.4 | 1.1 | 55.939906 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.395 | 1.5 | 1.8061 / 40.73 | element 1 |
| 2 | 31.2134 | 2.72 | air | asphere |
| 3 | 63.175 | 1.2 | 1.72342 / 37.95 | element 2 |
| 4 | 12.851 | 5.48 | 1.58913 / 61.14 | element 3 |
| 5 | -9.374 | 0.8 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -45.2526 | 2.1303 | 1.68893 / 31.16 | element 4, asphere |
| 8 | -23.6851 | 3.8345 | air |  |
| 9 | -8.1819 | 1.3 | 1.757 / 47.82 | element 5 |
| 10 | -39.5458 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 18.7934 | 1.7083E-04 | 6.6546E-06 | -2.6797E-07 | 1.0951E-08 |
| 7 | 0.4556 | 1.0912E-04 | 1.4962E-06 | -7.5156E-09 | 1.55E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.04 | mm | 0.116 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.07263 | mm | 0.0363 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 47.33 | mm | 0.189 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.49475 | mm | 0.106 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 78.5 | mm | 0.314 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.94007 | mm | 0.224 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
