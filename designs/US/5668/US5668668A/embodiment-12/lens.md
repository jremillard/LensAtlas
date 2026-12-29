# Zoom lens, 10 elements, 36 to 68 mm, f/3.61 to 4.61

- lens: US5668668A/embodiment-12
- source: US5668668A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.61 to 4.61
- half_field_deg: 32.05 to 18.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 10
elements and one aspheric surface. The focal length is 36 to 68 mm at f/3.61 to 4.61, with a half
field of 32.05 to 18.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.61 | 32.05 | 33.08385 | 12.42458 | 3.92552 | 39.884256 |
| 2 | 50 | 4.08 | 24.035 | 15.55442 | 16.2387 | 17.64084 | 39.884272 |
| 3 | 68 | 4.61 | 18.49 | 3.82044 | 10.62519 | 34.98832 | 39.88434 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.4394 | 1.9813 | 1.57309 / 42.7 | element 1 |
| 2 | 21.3054 | 10.4895 | air |  |
| 3 | -321.3854 | 1.3986 | 1.72 / 50.2 | element 2 |
| 4 | 48.7004 | 0.5827 | air |  |
| 5 | 31.3413 | 4.1958 | 1.79504 / 28.6 | element 3 |
| 6 | 71.2763 | d6 | air |  |
| 7 | 41.3074 | 4.662 | 1.6228 / 57 | element 4 |
| 8 | -60 | 1.1655 | 1.67163 / 38.8 | element 5 |
| 9 | -329.9649 | 1.1655 | air |  |
| 10 | 25.0017 | 1.1655 | 1.80454 / 39.6 | element 6 |
| 11 | 21.3604 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 18.1079 | 4.662 | 1.64 / 60 | element 7 |
| 14 | 62.6501 | 1.7483 | air |  |
| 15 | -88.436 | 7 | 1.7495 / 35.2 | element 8 |
| 16 | 19.517 | 2.331 | air |  |
| 17 | 65.4577 | 4 | 1.77279 / 49.5 | element 9 |
| 18 | -46.2966 | d18 | air |  |
| 19 | 174.5061 | 3 | 1.64 / 60 | element 10, asphere |
| 20 | -1067.7624 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | 3.1795E-06 | 2.0784E-09 | -3.4864E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
