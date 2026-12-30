# Zoom lens, 6 elements, 4.74 to 16.54 mm, f/2.92 to 5.76

- lens: US7599126B2/embodiment-5
- source: US7599126B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.74 to 16.54
- f_number: 2.92 to 5.76
- half_field_deg: 38.55 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 4.74 to 16.54 mm at f/2.92 to 5.76,
with a half field of 38.55 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.74 | 2.92 | 38.55 | 16.49 | 2.7 | 4.78 |
| 2 | 8.79 | 3.75 | 22.4 | 6.45 | 7 | 5.08 |
| 3 | 16.54 | 5.76 | 12.05 | 2.35 | 17.78 | 2.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.62 | 1.3 | 1.665 / 55.2 | element 1 |
| 2 | 5.394 | 1.332 | air | asphere |
| 3 | 10.39 | 1.7 | 1.923 / 20.9 | element 2 |
| 4 | 19.494 | d4 | air | stop, asphere |
| 5 | infinity | 0.3 | air |  |
| 6 | 4.332 | 1.969 | 1.805 / 41 | element 3, asphere |
| 7 | -24.44 | 0.5 | 1.755 / 27.5 | element 4 |
| 8 | 3.693 | 0.582 | air |  |
| 9 | 10.572 | 1.1 | 1.487 / 70.4 | element 5 |
| 10 | -13.751 | d10 | air |  |
| 11 | -268.064 | 1.4 | 1.75 / 45.4 | element 6, asphere |
| 12 | -13.878 | d12 | air | asphere |
| 13 | infinity | 0.9 | 1.517 / 64.2 |  |
| 14 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5814 | 2.649E-05 | -1.759E-05 | 1.597E-07 | 3.392E-09 |
| 4 | 5 | -1.373E-04 | 1.587E-05 | -3.585E-07 | 1.163E-10 |
| 6 | 0 | -5.954E-04 | -1.623E-05 | -2.576E-06 | 2.704E-07 |
| 11 | 0 | -1.834E-04 | -4.044E-05 | 2.363E-07 | -1.862E-08 |
| 12 | 0 | 6.049E-05 | -2.992E-05 | -3.988E-07 | 3.768E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.74 | mm | 0.019 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 8.79 | mm | 0.0352 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 16.54 | mm | 0.0662 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
