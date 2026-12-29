# Zoom lens, 8 elements, 18.454 to 28.84 mm, f/3.45 to 5.12

- lens: US5007719A/embodiment-4
- source: US5007719A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.454 to 28.84
- f_number: 3.45 to 5.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Varifocal imaging optical system having
moire eliminating function". It has 8 elements and 2 aspheric surfaces. The focal length is 18.454
to 28.84 mm at f/3.45 to 5.12. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d22 |
|---|---|---|---|---|---|---|
| 1 | 18.454 | 3.45 | not given | 0.654 | 9.191 | 13.751435 |
| 2 | 28.84 | 5.12 | not given | 6.24 | 1.056 | 17.224088 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air | stop |
| 2 | infinity | 1 | 1.51633 / 64.15 |  |
| 3 | infinity | 3.5 | air |  |
| 4 | infinity | 1 | 1.51633 / 64.15 |  |
| 5 | infinity | 0.5 | air |  |
| 6 | infinity | 1 | 1.79952 / 42.24 |  |
| 7 | infinity | d7 | air |  |
| 8 | 9.4521 | 2.021 | 1.51633 / 64.15 | element 1, asphere |
| 9 | -12.4347 | 1.3127 | 1.54869 / 45.55 | element 2 |
| 10 | 54.7151 | 0.5 | air |  |
| 11 | infinity | 3.5 | 1.54869 / 45.55 |  |
| 12 | infinity | 1 | air |  |
| 13 | -18.22 | 0.8597 | 1.6968 / 55.52 | element 3 |
| 14 | 6.3742 | 1.2921 | 1.883 / 40.78 | element 4 |
| 15 | 9.3375 | d15 | air |  |
| 16 | infinity | 2.827 | 1.72916 / 54.68 | element 5 |
| 17 | -21.9151 | 0.2 | air |  |
| 18 | 32.5576 | 2.5 | 1.72916 / 54.68 | element 6 |
| 19 | -86.3844 | 0.2 | air |  |
| 20 | 12.4283 | 2.9503 | 1.72916 / 54.68 | element 7 |
| 21 | -65.1394 | 0.97 | 1.84666 / 23.78 | element 8 |
| 22 | 18.0705 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 8 | 0 | 7.8326E-06 |
| 22 | 0 | -3.5872E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.454 | mm | 0.0738 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.051 | mm | 0.0522 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 28.84 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.598 | mm | 0.0624 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 13.7514),
  `bf_2` (calculated 17.2241). The patent means something else, or the number was misread.
