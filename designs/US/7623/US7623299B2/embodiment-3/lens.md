# Zoom lens, 20 elements, 1 mm, f/1.87

- lens: US7623299B2/embodiment-3
- source: US7623299B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.87.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.0548 | 1.6367 | 1.58913 / 61.3 | element 1 |
| 2 | 21.9858 | 6.3098 | air |  |
| 3 | 87.9983 | 2.7379 | 1.65844 / 50.9 | element 2 |
| 4 | -151.9657 | 0.2842 | air |  |
| 5 | 54.8202 | 1.069 | 1.6968 / 55.5 | element 3 |
| 6 | 27.0625 | 6.3819 | air |  |
| 7 | 55.0902 | 2.92 | 1.48749 / 70.4 | element 4 |
| 8 | -47.7401 | 0.3016 | air |  |
| 9 | 22.1424 | 0.9025 | 1.84666 / 23.8 | element 5 |
| 10 | 15.9194 | 5.1095 | 1.4565 / 90.3 | element 6 |
| 11 | -22.6561 | 0.6837 | 1.5168 / 64.2 | element 7 |
| 12 | -124.6613 | 0.3247 | air |  |
| 13 | 15.9313 | 2.3449 | 1.48749 / 70.4 | element 8 |
| 14 | -183.81 | 0.5368 | air |  |
| 15 | 91.4222 | 0.2735 | 1.883 / 40.8 | element 9 |
| 16 | 3.6956 | 1.0809 | air |  |
| 17 | -4.6904 | 0.9454 | 1.7725 / 49.6 | element 10 |
| 18 | 3.3394 | 1.6882 | 1.84666 / 23.8 | element 11 |
| 19 | 45.5199 | 14.8645 | air |  |
| 20 | infinity | 0.6047 | air | stop |
| 21 | 11.1968 | 1.3505 | 1.58913 / 61.3 | element 12, asphere |
| 22 | -10.4032 | 0.2665 | air |  |
| 23 | 11.0257 | 0.5414 | 1.84666 / 23.8 | element 13 |
| 24 | 5.2712 | 1.3392 | 1.58913 / 61.3 | element 14 |
| 25 | -13.1584 | 0.4727 | air |  |
| 26 | -12.2901 | 0.484 | 1.8042 / 46.5 | element 15 |
| 27 | 11.4654 | 0.6227 | air |  |
| 28 | -14.1912 | 1.4856 | 1.64769 / 33.8 | element 16 |
| 29 | 4.9588 | 1.4856 | 1.84666 / 23.8 | element 17 |
| 30 | 165.9091 | 6.8242 | air |  |
| 31 | 13.0236 | 1.5531 | 1.48749 / 70.4 | element 18 |
| 32 | -8.8958 | 0.3449 | air |  |
| 33 | 5.1931 | 2.049 | 1.58913 / 61.3 | element 19, asphere |
| 34 | -4.9541 | 0.702 | 1.84666 / 23.8 | element 20 |
| 35 | -146.0034 | 1.28 | air |  |
| 36 | infinity | 1.6731 | 1.5168 / 64.2 |  |
| 37 | infinity | 0.804814 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -6.27E-04 | -1.815E-05 | 3.07E-06 | -1.531E-07 |
| 33 | 0 | 1.307E-04 | -4.9E-05 | 1.077E-05 | -2.187E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints spaces for two more focal lengths, 17.45 and 39.02 mm. With them the lens gives
  18.96 and 33.51 mm and the image moves, so only the wide position is given here. No single
  misprint explains it.
