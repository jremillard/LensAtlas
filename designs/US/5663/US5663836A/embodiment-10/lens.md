# Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.65

- lens: US5663836A/embodiment-10
- source: US5663836A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 70
- f_number: 4.6 to 7.65
- half_field_deg: 37.65 to 25.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 6 elements and 4 aspheric surfaces. The focal length is 28 to 70 mm at f/4.6 to
7.65, with a half field of 37.65 to 25.5 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 28 | 4.6 | 37.65 | 32.29 | 27.999258 |
| 2 | 44.3 | 5.78 | not given | 14.188 | 39.373542 |
| 3 | 70 | 7.65 | 25.5 | 2.771 | 57.308597 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.038 | 1.8 | 1.8061 / 40.95 | element 1 |
| 2 | 15.451 | 5.51 | air | asphere |
| 3 | 22.995 | 4.1 | 1.80518 / 25.43 | element 2 |
| 4 | 45.524 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 12.575 | 5.5 | 1.58313 / 59.36 | element 3, asphere |
| 7 | -23.968 | 1.5 | 1.74077 / 27.79 | element 4 |
| 8 | infinity | 7.57 | air |  |
| 9 | -56.836 | 1.8 | 1.72916 / 54.68 | element 5, asphere |
| 10 | 635.461 | 4.56 | air |  |
| 11 | -41.402 | 1.8 | 1.6968 / 55.52 | element 6 |
| 12 | -56.311 | d12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.3711 | 2.7458E-07 | 8.9015E-09 | -7.1846E-11 |
| 6 | 0 | -4.4084E-06 | -4.3704E-08 | 7.5813E-10 |
| 9 | -0.0018 | -1.5417E-04 | -8.6017E-07 | -2.1284E-08 |
| 12 | 0 | -1.8827E-05 | -1.3806E-07 | 2.1554E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | lens table of Embodiment 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28 | mm | 0.112 | printed | lens table of Embodiment 10 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.65 deg, position 1 | 5.805 | mm | 0.116 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 20.5771). The
  patent means something else, or the number was misread.
