# Zoom lens, 7 elements, 5.36 to 16.71 mm, f/2.98 to 5.66

- lens: US7570435B2/embodiment-1
- source: US7570435B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.36 to 16.71
- f_number: 2.98 to 5.66
- half_field_deg: 35.01 to 11.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 4 aspheric surfaces. The focal length is 5.36 to 16.71 mm at f/2.98 to 5.66,
with a half field of 35.01 to 11.98 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.36 | 2.98 | 35.005 | 14.79 | 2.7 | 6.1 |
| 2 | 8.81 | 3.86 | 22.3 | 8.07 | 9.09 | 4.47 |
| 3 | 16.71 | 5.66 | 11.985 | 2.37 | 19.06 | 2.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.824 | 1.1 | 1.805 / 41 | element 1 |
| 2 | 6.287 | 2.433 | air | asphere |
| 3 | 12.887 | 1.4 | 2.4 / 17 | element 2 |
| 4 | 17.651 | d4 | air | stop, asphere |
| 5 | infinity | 0.3 | air |  |
| 6 | 4.617 | 1.9 | 1.805 / 41 | element 3, asphere |
| 7 | 30.191 | 0.5 | 1.717 / 29.5 | element 4 |
| 8 | 4.069 | 0.6 | air |  |
| 9 | 19.289 | 0.6 | 1.62 / 36.3 | element 5 |
| 10 | 4.413 | 1.2 | 1.589 / 61.3 | element 6 |
| 11 | -12.764 | d11 | air |  |
| 12 | -237.873 | 1.1 | 1.665 / 55.2 | element 7 |
| 13 | -15.297 | d13 | air | asphere |
| 14 | infinity | 0.9 | 1.517 / 64.2 |  |
| 15 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.3612 | 7.17E-06 | -3.185E-06 | -1.903E-09 | -1.34E-09 | 0 |
| 4 | 0 | -9.258E-05 | 1.154E-06 | 0 | 0 | 0 |
| 6 | 0 | -5.397E-04 | -1.839E-05 | 1.169E-07 | -3.148E-08 | 0 |
| 13 | 0 | 4.422E-04 | -5.274E-05 | 6.216E-06 | -3.426E-07 | 7.09E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.36 | mm | 0.0214 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 8.81 | mm | 0.0352 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 16.71 | mm | 0.0668 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
