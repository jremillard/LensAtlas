# Zoom lens, 8 elements, 28.82 to 82.8 mm, f/4.5 to 5.8

- lens: US5434710A/embodiment-3
- source: US5434710A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.82 to 82.8
- f_number: 4.5 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system comprising three lens
units". It has 8 elements and one aspheric surface. The focal length is 28.82 to 82.8 mm at f/4.5 to
5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.82 | 4.5 | not given | 44.55 | 7.42 | 38.957598 |
| 2 | 48.8 | 5.1 | not given | 17.54 | 5.36 | 54.785885 |
| 3 | 82.8 | 5.8 | not given | 2 | 3.23 | 80.758806 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.128 | 2.07 | 1.72916 / 54.68 | element 1 |
| 2 | 26.925 | 7.95 | air |  |
| 3 | 170.728 | 1.6 | 1.734 / 51.49 | element 2 |
| 4 | 35.33 | 3.95 | air |  |
| 5 | 30.091 | 3.83 | 1.78472 / 25.71 | element 3 |
| 6 | 48.099 | d6 | air |  |
| 7 | 21.734 | 3.81 | 1.5725 / 57.76 | element 4 |
| 8 | -346.256 | 0.13 | air |  |
| 9 | 33.12 | 2.28 | 1.63854 / 55.38 | element 5 |
| 10 | 62.532 | 1.46 | air |  |
| 11 | -55.771 | 1 | 1.78472 / 25.71 | element 6 |
| 12 | 67.074 | 2.76 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 36.192 | 4.54 | 1.65844 / 50.86 | element 7 |
| 15 | -37.405 | 2.92 | air |  |
| 16 | -50.215 | 1.38 | 1.757 / 47.87 | element 8, asphere |
| 17 | 66.89 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -3.4698E-05 | -5.759E-08 | 2.1514E-10 | -3.0408E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.82 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.94 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 48.8 | mm | 0.195 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.76 | mm | 0.219 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 82.8 | mm | 0.331 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.7 | mm | 0.323 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
