# Zoom lens, 10 elements, 6.33 to 17.89 mm, f/3.59 to 3.76

- lens: US7068429B1/embodiment-8
- source: US7068429B1
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.33 to 17.89
- f_number: 3.59 to 3.76
- half_field_deg: 31.2 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system with a vibration correction
function and imaging device using the zoom optical system". It has 10 elements and 4 aspheric
surfaces. The focal length is 6.33 to 17.89 mm at f/3.59 to 3.76, with a half field of 31.2 to 11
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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.33 | 3.59 | 31.2 | 1 | 9.94 | 4.57 | 2.13 | 0.013536 |
| 2 | 17.89 | 3.76 | 11 | 8.87 | 2.07 | 2.28 | 4.42 | 0.016021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.1355 | 0.85 | 1.92286 / 20.9 | element 1 |
| 2 | 15 | 2.57 | air |  |
| 3 | infinity | 11 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 24.6808 | 3 | 1.755 / 52.3 | element 2 |
| 6 | -41.3945 | 0.1 | air |  |
| 7 | 21.9558 | 2.16 | 1.72916 / 54.7 | element 3 |
| 8 | 63.5755 | d8 | air |  |
| 9 | -27.8884 | 0.6 | 1.816 / 46.6 | element 4 |
| 10 | 7.0788 | 1.26 | air |  |
| 11 | -18.0172 | 0.61 | 1.48749 / 70.2 | element 5 |
| 12 | 7.2293 | 1.78 | 1.84666 / 23.8 | element 6 |
| 13 | 36.1327 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 7.6985 | 1.81 | 1.50842 / 56.4 | element 7, asphere |
| 16 | -41.4842 | d16 | air | asphere |
| 17 | 8.968 | 0.79 | 1.92286 / 18.9 | element 8 |
| 18 | 5.13 | 2.73 | 1.48749 / 70.2 | element 9 |
| 19 | -18.6249 | d19 | air |  |
| 20 | -29.4777 | 1.1 | 1.56865 / 58.6 | element 10, asphere |
| 21 | 133.6135 | 7.4 | air | asphere |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.294346 | -3.0695788E-05 | 2.3647524E-06 | 6.0199312E-07 | -5.491052E-09 |
| 16 | 0.000703 | 2.8737843E-04 | 6.784671E-06 | 2.5669079E-07 | 1.1245649E-08 |
| 20 | 0.0674416 | -3.1175357E-04 | -8.5756296E-06 | -1.4590651E-07 | 8.3095512E-09 |
| 21 | -0.44731 | 1.5628491E-04 | -1.4461873E-05 | 4.4540426E-07 | -2.0065553E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.33 | mm | 0.0253 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 17.89 | mm | 0.0716 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
