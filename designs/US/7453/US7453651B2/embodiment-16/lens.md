# Zoom lens, 6 elements, 6.23 to 17.71 mm, f/2.85 to 5.23

- lens: US7453651B2/embodiment-16
- source: US7453651B2
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.23 to 17.71
- f_number: 2.85 to 5.23
- half_field_deg: 37.17 to 14.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 6 elements and 6 aspheric surfaces. The focal length is 6.23 to 17.71 mm at f/2.85 to 5.23, with
a half field of 37.17 to 14.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.23 | 2.85 | 37.17 | 13.88 | 8.69 | 0.69 | 0.483936 |
| 2 | 10.51 | 3.73 | 23.565 | 6.21 | 10.43 | 2.57 | 0.474432 |
| 3 | 17.71 | 5.23 | 14.53 | 1.78 | 12.36 | 6.5 | 0.450491 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.866 | 0.77 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 5.133 | 2.47 | air | asphere |
| 3 | 9.506 | 1.3 | 1.92286 / 20.88 | element 2 |
| 4 | 16.473 | d4 | air |  |
| 5 | 7.179 | 1.62 | 1.5924 / 68.3 | element 3, asphere |
| 6 | -11.033 | 0.74 | air | asphere |
| 7 | -143.541 | 0.76 | 1.80518 / 25.46 | element 4 |
| 8 | 10.556 | 1.42 | air |  |
| 9 | -14.646 | 1.06 | 1.48749 / 70.45 | element 5 |
| 10 | -6.107 | d10 | air |  |
| 11 | -19.613 | 1.2 | 1.60717 / 29 | element 6, asphere |
| 12 | -100.844 | d12 | air | asphere |
| 13 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 14 | infinity | 0.64 | air |  |
| 15 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 6.64606E-04 | -5.502E-05 | 2.52946E-06 | -5.9227E-08 | 5.46475E-10 |
| 2 | 0 | 2.25478E-04 | -6.75473E-05 | 3.87724E-07 | 9.67723E-08 | -4.8419E-09 |
| 5 | 0 | -5.69565E-04 | 4.73935E-06 | -1.50191E-06 | 0 | 0 |
| 6 | 0 | 6.86601E-04 | -2.49386E-06 | -1.00973E-06 | 0 | 0 |
| 11 | 0 | -3.2576E-03 | -4.04336E-04 | 5.41499E-05 | -3.60383E-06 | 4.51093E-08 |
| 12 | 0 | -3.46189E-03 | -1.09018E-04 | 1.73862E-05 | -1.08208E-06 | 1.80298E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.23 | mm | 0.0249 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 10.51 | mm | 0.042 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 17.71 | mm | 0.0708 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
