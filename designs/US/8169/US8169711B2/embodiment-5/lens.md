# Zoom lens, 12 elements, 4.4 to 86.13 mm, f/2.85 to 5.41

- lens: US8169711B2/embodiment-5
- source: US8169711B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 4.4 to 86.13
- f_number: 2.85 to 5.41
- half_field_deg: 38.41 to 19.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.4 to 86.13 mm at f/2.85
to 5.41, with a half field of 38.41 to 19.2 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d22 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.85 | 38.41 | 0.7 | 31.32 | 3.74 | 2.17 | 4.31 | 6.21 | 0.994343 |
| 2 | 14.6 | 4.41 | 19.205 | 23.51 | 10.24 | 1.5 | 4.59 | 2.92 | 13.33 | 0.984737 |
| 3 | 105 | 6 | 19.205 | 62.17 | 1.53 | 1.5 | 5.45 | 25.85 | 8.71 | 1.001036 |
| 4 | 5.78 | 3.14 | 38.41 | 4.61 | 24.26 | 2.92 | 2.66 | 4.31 | 7.33 | 1.002864 |
| 5 | 40.51 | 5.22 | 19.205 | 47.46 | 3.4 | 1.55 | 5.22 | 4.92 | 19.24 | 0.98845 |
| 6 | 86.13 | 5.41 | 19.205 | 60.69 | 1.5 | 1.68 | 5.21 | 18.74 | 13.37 | 0.988236 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.712 | 1.6 | 1.8061 / 33.3 | element 1 |
| 2 | 47.557 | 4.4 | 1.497 / 81.5 | element 2 |
| 3 | 3130.394 | 0.2 | air |  |
| 4 | 49.171 | 3.5 | 1.63854 / 55.4 | element 3 |
| 5 | 260.112 | d5 | air |  |
| 6 | 73.003 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.761 | 2.5 | air |  |
| 8 | 24.738 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 12.16 | 2.7 | air |  |
| 10 | -26.193 | 0.7 | 1.83481 / 42.7 | element 6 |
| 11 | 1132.75 | 0.2 | air |  |
| 12 | 20.45 | 2 | 1.94595 / 18 | element 7 |
| 13 | 1069.346 | d13 | air |  |
| 14 | infinity | 0 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 9.088 | 3 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -95.386 | 2.26 | air | asphere |
| 18 | 25.376 | 0.7 | 1.84666 / 23.9 | element 9 |
| 19 | 8.716 | 0.5 | air |  |
| 20 | 16.452 | 2 | 1.48749 / 70.2 | element 10 |
| 21 | -17.657 | 0.3 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 103.328 | 1 | 1.48749 / 70.2 | element 11 |
| 24 | 23.001 | d24 | air |  |
| 25 | 18.25 | 2 | 1.48749 / 70.2 | element 12 |
| 26 | 202.492 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -1.34841 | 1.02225E-04 | 2.58085E-07 | 4.57761E-09 |
| 17 | 33.6394 | 7.5165E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.87 | mm | 0.0315 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 14.6 | mm | 0.0584 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.99 | mm | 0.06 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.37 | mm | 0.0525 | printed | lens table of Embodiment 5 in text.md |
| f_4 | focal length | position 4 | 5.78 | mm | 0.0231 | printed | lens table of Embodiment 5 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 8.99 | mm | 0.036 | printed | lens table of Embodiment 5 in text.md |
| f_5 | focal length | position 5 | 40.51 | mm | 0.162 | printed | lens table of Embodiment 5 in text.md |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 20.9 | mm | 0.0836 | printed | lens table of Embodiment 5 in text.md |
| f_6 | focal length | position 6 | 86.13 | mm | 0.345 | printed | lens table of Embodiment 5 in text.md |
| bf_6 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 6 | 15.03 | mm | 0.0601 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
