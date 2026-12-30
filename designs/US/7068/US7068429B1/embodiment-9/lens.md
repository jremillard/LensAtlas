# Zoom lens, 11 elements, 6.35 to 17.94 mm, f/3.6 to 3.79

- lens: US7068429B1/embodiment-9
- source: US7068429B1
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.35 to 17.94
- f_number: 3.6 to 3.79
- half_field_deg: 31.1 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system with a vibration correction
function and imaging device using the zoom optical system". It has 11 elements and 4 aspheric
surfaces. The focal length is 6.35 to 17.94 mm at f/3.6 to 3.79, with a half field of 31.1 to 10.8
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.35 | 3.6 | 31.1 | 1 | 10 | 5.31 | 2.63 | 0.000966 |
| 2 | 17.94 | 3.79 | 10.8 | 8.82 | 2.18 | 2.53 | 5.41 | -0.000379 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.528 | 0.85 | 1.92286 / 20.9 | element 1 |
| 2 | 19.5718 | 2.06 | air |  |
| 3 | infinity | 11 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | infinity | 2.5 | 1.72916 / 54.7 | element 2 |
| 6 | -30.0618 | 0.1 | air |  |
| 7 | 16.0448 | 2.57 | 1.72916 / 54.7 | element 3 |
| 8 | 9606.2976 | d8 | air |  |
| 9 | -26.5556 | 0.6 | 1.6393 / 44.9 | element 4 |
| 10 | 6.0137 | 1.4 | air |  |
| 11 | -18.0172 | 0.61 | 1.51742 / 52.4 | element 5 |
| 12 | 6.1246 | 1.85 | 1.84666 / 23.8 | element 6 |
| 13 | 26.0678 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 6.3267 | 1.88 | 1.56865 / 58.6 | element 7, asphere |
| 16 | -28.5865 | 0.3 | air | asphere |
| 17 | 7.7735 | 0.6 | 1.84666 / 23.8 | element 8 |
| 18 | 5.5358 | d18 | air |  |
| 19 | 8.0155 | 0.9 | 1.92286 / 18.9 | element 9 |
| 20 | 5 | 2.57 | 1.48749 / 70.2 | element 10 |
| 21 | 206.8109 | d21 | air |  |
| 22 | -1669.297 | 1.24 | 1.50842 / 56.4 | element 11, asphere |
| 23 | -48.5474 | 4.96 | air | asphere |
| 24 | infinity | 1 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.4297955 | -2.3539724E-04 | 1.6903292E-06 | 6.1118535E-07 | -5.2310178E-09 |
| 16 | 0.0011593 | 1.5094537E-04 | 6.8862656E-06 | 2.6514713E-07 | 1.0489364E-08 |
| 22 | 0.0661117 | -1.6216354E-05 | -1.0893213E-05 | -3.966934E-07 | 9.9528493E-09 |
| 23 | -0.4461051 | 5.6572346E-04 | -2.4120213E-05 | 3.5330598E-07 | -1.9060788E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.35 | mm | 0.0254 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 17.94 | mm | 0.0718 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
