# Zoom lens, 11 elements, 4.42 to 132 mm, f/2.87 to 5.76

- lens: US8331034B2/embodiment-4
- source: US8331034B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.42 to 132
- f_number: 2.87 to 5.76
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 4.42 to 132 mm
at f/2.87 to 5.76. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 2.87 | not given | 0.78 | 33.41 | 10.41 | 2 | 4.72 | 9.09 | 0.488875 |
| 2 | 7.59 | 3.42 | not given | 6.57 | 22.4 | 5.12 | 3.67 | 5.84 | 10.6 | 0.49294 |
| 3 | 23.9 | 4.3 | not given | 30.23 | 8.31 | 3.39 | 5.89 | 4.59 | 18.55 | 0.491403 |
| 4 | 132 | 5.76 | not given | 56.61 | 1.73 | 1.35 | 9.81 | 17 | 9.64 | 0.476675 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.347 | 1.6 | 1.8061 / 33.3 | element 1 |
| 2 | 49.639 | 4.89 | 1.497 / 81.5 | element 2 |
| 3 | -177.205 | 0.18 | air |  |
| 4 | 42.896 | 3 | 1.60311 / 60.6 | element 3 |
| 5 | 138.111 | d5 | air |  |
| 6 | 93.418 | 1 | 1.84862 / 40 | element 4 |
| 7 | 7.704 | 5.02 | air | asphere |
| 8 | -30.312 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 36.11 | 0.3 | air |  |
| 10 | 18.112 | 2 | 1.94595 / 18 | element 6 |
| 11 | 95.392 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.384 | 2.91 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -93.636 | 3.16 | air | asphere |
| 15 | 29.195 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 9.894 | 0.45 | air |  |
| 17 | 17.618 | 1.81 | 1.48749 / 70.2 | element 9 |
| 18 | -19.844 | d18 | air |  |
| 19 | 367.114 | 0.7 | 1.48749 / 70.2 | element 10 |
| 20 | 22.067 | d20 | air |  |
| 21 | 17.549 | 1.65 | 1.48749 / 70.2 | element 11 |
| 22 | -2151.908 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0787705 | -2.08842E-05 | -6.77575E-08 | 5.93737E-09 | -3.42438E-10 |
| 13 | 0.661411 | -1.47276E-04 | -9.84917E-07 | -2.08424E-08 | 0 |
| 14 | -10.0023 | 6.40118E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.12 | mm | 0.0405 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 7.59 | mm | 0.0304 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.63 | mm | 0.0465 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 23.9 | mm | 0.0956 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 19.58 | mm | 0.0783 | printed | lens table of Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 132 | mm | 0.528 | printed | lens table of Embodiment 4 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.66 | mm | 0.066 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
