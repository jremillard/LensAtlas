# Zoom lens, 7 elements, 6.6 to 18.82 mm, f/1.96 to 3.66

- lens: US7626768B2/embodiment-18
- source: US7626768B2
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 18.82
- f_number: 1.96 to 3.66
- half_field_deg: 35.73 to 13.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 6 aspheric surfaces. The focal length is 6.6 to 18.82 mm at f/1.96 to 3.66, with
a half field of 35.73 to 13.35 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.6 | 1.96 | 35.735 | 13.53 | 8.19 | 0.488708 |
| 2 | 11.16 | 2.59 | 22.035 | 5.75 | 12.3 | 0.497134 |
| 3 | 18.82 | 3.66 | 13.345 | 1.15 | 19.23 | 0.506208 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.897 | 0.76 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 6.06 | 3.11 | air | asphere |
| 3 | 10.235 | 1.79 | 1.84666 / 23.78 | element 2 |
| 4 | 35.572 | 1.47 | air |  |
| 5 | -11.491 | 0.6 | 1.713 / 53.93 | element 3 |
| 6 | -975.094 | d6 | air |  |
| 7 | 7.081 | 2.37 | 1.63246 / 63.8 | element 4, asphere |
| 8 | -24.413 | 0.76 | air | asphere |
| 9 | 9.621 | 0.6 | 1.94595 / 17.98 | element 5 |
| 10 | 5.884 | 2.57 | air |  |
| 11 | -48.524 | 1.23 | 1.51742 / 52.15 | element 6 |
| 12 | -9.264 | d12 | air |  |
| 13 | 22.153 | 0.8 | 1.5247 / 56.24 | element 7, asphere |
| 14 | 11.862 | 0.56 | air | asphere |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 9.08795E-04 | -5.66115E-05 | 1.79363E-06 | -2.64987E-08 | 1.55558E-10 |
| 2 | 0 | 7.05999E-04 | -5.62207E-05 | -4.84236E-08 | 6.52311E-08 | -1.39692E-09 |
| 7 | 0 | -3.29615E-04 | -8.69046E-07 | -1.90336E-08 | -3.22161E-09 | 0 |
| 8 | 0 | 3.6973E-04 | -9.71883E-07 | -5.82142E-08 | 0 | 0 |
| 13 | 0 | -7.92748E-03 | 6.45709E-04 | -2.23222E-05 | 6.79738E-08 | 3.12782E-09 |
| 14 | 0 | -9.80709E-03 | 7.96636E-04 | -2.87699E-05 | 2.84988E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 11.16 | mm | 0.0446 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 18.82 | mm | 0.0753 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
