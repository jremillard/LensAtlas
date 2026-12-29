# Zoom lens, 18 elements, 29.275 to 194.909 mm, f/4.65 to 5.8

- lens: US5442485A/embodiment-5
- source: US5442485A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.275 to 194.909
- f_number: 4.65 to 5.8
- half_field_deg: 36.46 to 6.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 18 elements and
2 aspheric surfaces. The focal length is 29.275 to 194.909 mm at f/4.65 to 5.8, with a half field of
36.46 to 6.33 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d24 | d34 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29.275 | 4.65 | 36.46 | 1 | 20.508 | 14.344 | 7.919 | 0.758 | 40.151206 |
| 2 | 62.544 | 5.1 | 19.08 | 13.407 | 11.975 | 8.992 | 5.16 | 24.337 | 40.116109 |
| 3 | 194.909 | 5.797 | 6.33 | 39.563 | 3.148 | 1 | 1 | 36.647 | 40.169906 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.7236 | 1 | 1.84666 / 23.88 | element 1 |
| 2 | 62.8563 | 0.3766 | air |  |
| 3 | 67.6458 | 5.35 | 1.6968 / 55.52 | element 2 |
| 4 | 1785.8395 | 0.1 | air |  |
| 5 | 57.8493 | 5.7892 | 1.497 / 81.61 | element 3 |
| 6 | 628.7941 | d6 | air |  |
| 7 | 12884.0401 | 1 | 1.83481 / 42.72 | element 4 |
| 8 | 27.4022 | 2.9371 | air |  |
| 9 | 145.5121 | 1 | 1.83481 / 42.72 | element 5 |
| 10 | 36.4759 | 0.15 | air |  |
| 11 | 34.8456 | 4.1813 | 1.84666 / 23.88 | element 6 |
| 12 | -103.4639 | 0.1 | air |  |
| 13 | -105.3854 | 1 | 1.795 / 45.29 | element 7 |
| 14 | 41.6391 | d14 | air |  |
| 15 | -37.5722 | 1 | 1.589 / 48.61 | element 8 |
| 16 | 27.2742 | 2.3928 | 1.80518 / 25.43 | element 9 |
| 17 | 2858.476 | 1.0133 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 38.1813 | 2.4405 | 1.6583 / 57.33 | element 10 |
| 20 | 1943.2934 | 0.1 | air |  |
| 21 | 31.9335 | 4.0346 | 1.497 / 81.61 | element 11 |
| 22 | -53.2192 | 0.8036 | air |  |
| 23 | -32.4836 | 1 | 1.84666 / 23.88 | element 12, asphere |
| 24 | 376.412 | d24 | air |  |
| 25 | 25.3004 | 5.6235 | 1.54072 / 47.2 | element 13 |
| 26 | -58.6972 | 0.15 | air |  |
| 27 | 34.9515 | 1 | 1.83481 / 42.72 | element 14 |
| 28 | 16.5988 | 0.3738 | air |  |
| 29 | 17.7112 | 3.4369 | 1.497 / 81.61 | element 15 |
| 30 | 38.3591 | 0.55 | air |  |
| 31 | 39.6764 | 2.2375 | 1.74 / 28.29 | element 16 |
| 32 | 162.2746 | 1.6873 | air |  |
| 33 | -91.5226 | 4.5889 | 1.7432 / 49.31 | element 17, asphere |
| 34 | 47.0749 | d34 | air |  |
| 35 | 36.8204 | 1.9072 | 1.497 / 81.61 | element 18 |
| 36 | 45.1468 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 1.5025E-06 | 6.7694E-09 | -1.3059E-11 | 1.0743E-13 |
| 33 | 0 | -3.1782E-05 | -5.9515E-08 | 1.3714E-10 | -2.015E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.275 | mm | 0.117 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 62.544 | mm | 0.25 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 194.909 | mm | 0.78 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
