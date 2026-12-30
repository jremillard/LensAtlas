# Compact camera zoom lens, 39-121 mm, example 4

- lens: US6710935B2/example-4
- source: US6710935B2
- example: Example 4 in text.md
- type: compact camera zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.987 to 120.815
- f_number: 5.57 to 12.95
- half_field_deg: 28.2 to 10
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera zoom lens by Olympus Corporation from the patent "Zoom optical system and camera
using the same". It has 7 elements and 4 aspheric surfaces. The focal length is 38.987 to 120.815 mm
at f/5.57 to 12.95, with a half field of 28.2 to 10 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 38.987 | 5.57 | 28.2 | 2.5 | 11.06 | 10 |
| 2 | 66.069 | 8.14 | 17.7 | 7.56 | 6 | 26.12 |
| 3 | 120.815 | 12.95 | 10 | 11.51 | 2.05 | 57.86 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.4 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | -54.607 | 0.2 | air |  |
| 3 | 17.635 | 2.97 | 1.497 / 81.54 | element 2 |
| 4 | -159.899 | d4 | air |  |
| 5 | -15.76 | 1 | 1.788 / 47.37 | element 3 |
| 6 | 26.866 | 0.21 | air |  |
| 7 | 12.999 | 2.5 | 1.56732 / 42.82 | element 4 |
| 8 | 217.826 | 1 | air |  |
| 9 | 30.227 | 2.57 | 1.58313 / 59.38 | element 5, asphere |
| 10 | -15.201 | 0.8 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | -27.082 | 2.5 | 1.58423 / 30.49 | element 6, asphere |
| 13 | -24.253 | 2.94 | air | asphere |
| 14 | -9.325 | 1.5 | 1.72916 / 54.68 | element 7 |
| 15 | -45.282 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | 8.2881E-06 | 2.05525E-08 | 2.70369E-07 | -2.65756E-09 | -1.23506E-10 |
| 10 | 0 | 1.84138E-04 | 3.28778E-06 | -1.33644E-07 | 2.42402E-08 | -8.59865E-10 |
| 12 | 0 | 9.14163E-05 | -6.83379E-06 | 4.04293E-07 | -9.35746E-09 | 8.41597E-11 |
| 13 | 0 | -4.8554E-05 | -3.46263E-06 | 1.54908E-07 | -3.02491E-09 | 2.29389E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.987 | mm | 0.156 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10 | mm | 0.233922 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 66.069 | mm | 0.264 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.12 | mm | 0.396414 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 120.815 | mm | 0.483 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.86 | mm | 0.72489 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
