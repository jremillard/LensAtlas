# Zoom lens, 8 elements, 9 to 54 mm, f/2.8

- lens: US4995707A/embodiment-4
- source: US4995707A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54
- f_number: 2.8
- half_field_deg: 25 to 4.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 8 elements
and 3 aspheric surfaces. The focal length is 9 to 54 mm at f/2.8, with a half field of 25 to 4.45
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d9 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 2.997 | 5.718 | 34.536 | 22.938084 |
| 2 | 22 | 2.8 | not given | 22.891 | 13.148 | 7.212 | 22.937999 |
| 3 | 54 | 2.8 | 4.45 | 34.871 | 4.599 | 3.781 | 22.937137 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.5978 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 54.6822 | 8.4645 | 1.60311 / 60.7 | element 2 |
| 3 | -170.0069 | 0.125 | air |  |
| 4 | 38.796 | 4.4327 | 1.60311 / 60.7 | element 3 |
| 5 | 124.0763 | d5 | air |  |
| 6 | -18.2073 | 0.9988 | 1.60311 / 60.7 | element 4, asphere |
| 7 | 12.0955 | d7 | air |  |
| 8 | -35.2295 | 1.4523 | 1.84666 / 23.78 | element 5 |
| 9 | -23.5161 | d9 | air |  |
| 10 | infinity | 2.9726 | air | stop |
| 11 | 22.2896 | 4.3361 | 1.7495 / 35.27 | element 6, asphere |
| 12 | 63.5937 | 12.0062 | air |  |
| 13 | -14.6718 | 0.726 | 1.84666 / 23.78 | element 7 |
| 14 | -173.6711 | 0.5703 | air |  |
| 15 | 26.0755 | 3.3425 | 1.60311 / 60.7 | element 8 |
| 16 | -9.8381 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.7013E-04 | -4.9325E-07 | 5.1169E-10 |
| 11 | 0 | -6.6259E-06 | -1.3915E-06 | 3.5898E-08 |
| 16 | 0 | 1.8039E-04 | 1.894E-06 | 7.8182E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
