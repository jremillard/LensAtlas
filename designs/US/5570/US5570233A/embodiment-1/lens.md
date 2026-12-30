# Zoom lens, 10 elements, 3 to 30 mm, f/1.8 to 2.66

- lens: US5570233A/embodiment-1
- source: US5570233A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 30
- f_number: 1.8 to 2.66
- half_field_deg: 38 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 10
elements and 3 aspheric surfaces. The focal length is 3 to 30 mm at f/1.8 to 2.66, with a half field
of 38 to 4.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 1.8 | 38 | 0.8 | 11.694 | 7.102 | 2.501 | 1 | 1.263687 |
| 2 | 9.487 | not given | 14 | 13.362 | 3.777 | 2.948 | 3.094 | 4.561 | 1.263782 |
| 3 | 30 | 2.66 | 4.5 | 26.43 | 1.2 | 1.5 | 3.68 | 5.423 | 1.263696 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.0193 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 25.9933 | 4.55 | 1.60311 / 60.7 | element 2 |
| 3 | 481.7068 | 0.15 | air |  |
| 4 | 25.634 | 2.7 | 1.48749 / 70.2 | element 3 |
| 5 | 62.6362 | d5 | air |  |
| 6 | 37.6831 | 0.7 | 1.7725 / 49.66 | element 4 |
| 7 | 4.484 | 2.9233 | air |  |
| 8 | -15.7196 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 6.9803 | 2.4 | 1.80518 / 25.43 | element 6 |
| 10 | 24.3972 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 11.0062 | 2.35 | 1.6691 / 55.4 | element 7, asphere |
| 13 | -19.5384 | 0.15 | air |  |
| 14 | 9.0664 | 1.8724 | 1.60311 / 60.7 | element 8 |
| 15 | 436.7748 | 0.7 | 1.84666 / 23.78 | element 9 |
| 16 | 6.9721 | d16 | air |  |
| 17 | 16.3017 | 3.1 | 1.6691 / 55.4 | element 10, asphere |
| 18 | -13.9573 | d18 | air |  |
| 19 | infinity | 2.9 | 1.54771 / 62.83 | plate |
| 20 | infinity | 1.6 | 1.52427 / 70.2 | plate |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.75 | 1.48749 / 70.2 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.7798E-04 | 2.7756E-05 | -3.33E-06 | 1.1627E-07 |
| 12 | 0 | -3.2921E-04 | 1.6336E-05 | -1.2277E-06 | 2.6872E-08 |
| 17 | 0 | -2.3109E-04 | 2.356E-05 | -2.9214E-06 | 1.2596E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.012 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 9.487 | mm | 0.053 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
