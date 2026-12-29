# Zoom lens, 6 elements, 18.375 to 28.36 mm, f/3.45 to 5.12

- lens: US5007719A/lens-table-2
- source: US5007719A
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.375 to 28.36
- f_number: 3.45 to 5.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Varifocal imaging optical system having
moire eliminating function". It has 6 elements and 2 aspheric surfaces. The focal length is 18.375
to 28.36 mm at f/3.45 to 5.12. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d9 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.375 | 3.45 | not given | 1.1 | 0.646 | 3.694 | 4.679861 |
| 2 | 28.36 | 5.12 | not given | 0.76 | 4.18 | 0.5 | 5.580994 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air | stop |
| 2 | infinity | 1 | 1.51633 / 64.15 |  |
| 3 | infinity | 3.5 | air |  |
| 4 | infinity | 1 | 1.51633 / 64.15 |  |
| 5 | infinity | 3.2 | air |  |
| 6 | infinity | 9 | 1.79952 / 42.24 |  |
| 7 | infinity | d7 | air |  |
| 8 | 11.6553 | 3.07 | 1.51633 / 64.15 | element 1, asphere |
| 9 | 39.8394 | d9 | air |  |
| 10 | infinity | 7.7843 | 1.54869 / 45.55 |  |
| 11 | infinity | 1.2 | air |  |
| 12 | -9.2241 | 0.8 | 1.883 / 40.78 | element 2 |
| 13 | 40.0065 | d13 | air |  |
| 14 | infinity | 1.7972 | 1.72916 / 54.68 | element 3 |
| 15 | -12.4589 | 0.2 | air |  |
| 16 | 849.8133 | 2.5 | 1.72916 / 54.68 | element 4 |
| 17 | -33.9956 | 0.2 | air |  |
| 18 | 11.3343 | 2.9503 | 1.72916 / 54.68 | element 5 |
| 19 | infinity | 0.97 | 1.84666 / 23.78 | element 6 |
| 20 | 19.918 | 1.87 | air | asphere |
| 21 | infinity | 10.5 | 1.54869 / 45.55 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0 | 3.3703E-05 | 5.15E-07 |
| 20 | 0 | 2.4884E-05 | 3.8686E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.375 | mm | 0.0735 | printed | lens table of Lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.983 | mm | 0.0159 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 28.36 | mm | 0.113 | printed | lens table of Lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.983 | mm | 0.0159 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 4.67986),
  `bf_2` (calculated 5.58099). The patent means something else, or the number was misread.
