# Zoom lens, 15 elements, 9.1 to 71.7 mm, f/2 to 24

- lens: US5627682A/embodiment-2
- source: US5627682A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.1 to 71.7
- f_number: 2 to 24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements and
4 aspheric surfaces. The focal length is 9.1 to 71.7 mm at f/2 to 24. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d17 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 9.1 | 2 | not given | 1.5 | 18.3861 | 17.8087 | 13.895534 |
| 2 | 24 | 9.1 | not given | 19.9393 | 2.298 | 15.4575 | 13.895545 |
| 3 | 71.7 | 24 | not given | 29.8404 | 6.7145 | 1.2 | 13.859672 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.5699 | 1.9 | 1.84666 / 23.78 | element 1 |
| 2 | 52.5224 | 6 | 1.48749 / 70.2 | element 2 |
| 3 | 286.3686 | 0.1 | air |  |
| 4 | 55.0921 | 5.2 | 1.497 / 81.61 | element 3 |
| 5 | -3155.7128 | 0.1 | air |  |
| 6 | 34.6968 | 4.1044 | 1.497 / 81.61 | element 4 |
| 7 | 73.0856 | d7 | air |  |
| 8 | 80.4134 | 1 | 1.741 / 52.68 | element 5 |
| 9 | 12.1471 | 5.1 | air |  |
| 10 | -187.9869 | 1 | 1.741 / 52.68 | element 6 |
| 11 | 26.8725 | 0.2 | air |  |
| 12 | 18.9675 | 3.2042 | 1.78472 / 25.68 | element 7 |
| 13 | 161.1782 | d13 | air |  |
| 14 | -15.7363 | 1 | 1.497 / 81.61 | element 8, asphere |
| 15 | 45.3666 | 0.5 | air |  |
| 16 | -211.5343 | 1.4 | 1.74077 / 27.79 | element 9 |
| 17 | -63.4673 | d17 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | 13.559 | 4.2 | 1.618 / 63.38 | element 10, asphere |
| 20 | -19.6267 | 0.8 | 1.6668 / 33.04 | element 11 |
| 21 | -143.1055 | 0.1 | air |  |
| 22 | 16.4577 | 2.4876 | 1.618 / 63.38 | element 12, asphere |
| 23 | -75.5136 | 0.1 | air |  |
| 24 | 17.8448 | 1.3774 | 1.6727 / 32.1 | element 13 |
| 25 | 8.6379 | 2.4661 | air | asphere |
| 26 | 30.3018 | 1 | 1.7847 / 26.22 | element 14 |
| 27 | 16.1955 | 2.498 | air |  |
| 28 | -87.9256 | 1.6 | 1.618 / 63.38 | element 15 |
| 29 | -18.2255 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 3.1322E-05 | 1.1608E-07 |
| 19 | 0 | -4.093E-05 | -5.4779E-07 |
| 22 | 0 | -7.4567E-05 | 2.6627E-07 |
| 25 | 0 | 5.8984E-05 | 6.2966E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 71.7 | mm | 0.287 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
