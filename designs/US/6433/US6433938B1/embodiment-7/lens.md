# Zoom lens, 12 elements, 28.985 to 135.274 mm, f/4.52 to 7.09

- lens: US6433938B1/embodiment-7
- source: US6433938B1
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.985 to 135.274
- f_number: 4.52 to 7.09
- half_field_deg: 38.25 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
one aspheric surface. The focal length is 28.985 to 135.274 mm at f/4.52 to 7.09, with a half field
of 38.25 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 28.985 | 4.523 | 38.25 | 0.9 | 19.662 | 9.973 | 39.906566 |
| 2 | 62.27 | 5.806 | 18.5 | 15.972 | 9.225 | 4.719 | 58.016054 |
| 3 | 135.274 | 7.088 | 8.75 | 30.772 | 1.114 | 1.879 | 74.301659 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.997 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 54.705 | 6.65 | 1.48749 / 70.23 | element 2 |
| 3 | -284.13 | 0.2 | air |  |
| 4 | 43.317 | 5 | 1.65844 / 50.88 | element 3 |
| 5 | 177.308 | d5 | air |  |
| 6 | 251.244 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 15.857 | 4.477 | air |  |
| 8 | -70.608 | 1.6 | 1.72916 / 54.68 | element 5 |
| 9 | 28.141 | 0.2 | air |  |
| 10 | 23.641 | 3.45 | 1.84666 / 23.78 | element 6 |
| 11 | -171.788 | 0.9 | air |  |
| 12 | -36.722 | 1.45 | 1.7725 / 49.6 | element 7 |
| 13 | -138.879 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 40.925 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | -51.775 | 0.2 | air |  |
| 17 | 27.338 | 2.8 | 1.48749 / 70.23 | element 9 |
| 18 | 15871 | 2.798 | air |  |
| 19 | -39.168 | 1.54 | 1.80809 / 22.76 | element 10 |
| 20 | -2700.401 | d20 | air |  |
| 21 | 35.233 | 5 | 1.51633 / 64.14 | element 11 |
| 22 | -39.501 | 6.779 | air |  |
| 23 | -400 | 1.7 | 1.75512 / 45.6 | element 12, asphere |
| 24 | 67.142 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -2.804E-05 | -4.9662E-08 | -3.6171E-12 | -4.78E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.985 | mm | 0.116 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.91 | mm | 0.16 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 62.27 | mm | 0.249 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.023 | mm | 0.232 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 135.274 | mm | 0.541 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.321 | mm | 0.297 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
