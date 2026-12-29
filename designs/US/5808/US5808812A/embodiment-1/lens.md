# Zoom lens, 6 elements, 39.33 to 101.33 mm, f/4.66 to 9.21

- lens: US5808812A/embodiment-1
- source: US5808812A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.33
- f_number: 4.66 to 9.21
- half_field_deg: 28.23 to 8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 39.33 to 101.33 mm at f/4.66 to 9.21, with a half field of
28.23 to 8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.66 | 28.23 | 17.20936 | 8.619345 |
| 2 | 63.13 | 6.63 | 18.6 | 8.27679 | 31.732008 |
| 3 | 101.33 | 9.21 | 8 | 2.7119 | 68.830411 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.6322 | 1.5 | 1.6968 / 55.53 | element 1 |
| 2 | 18.1887 | 1.769 | air |  |
| 3 | 30.771 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 34.4125 | 6.39 | air | asphere |
| 5 | 47.9248 | 3.0342 | 1.84666 / 23.78 | element 3 |
| 6 | 20.1108 | 7.3682 | 1.60729 / 49.19 | element 4 |
| 7 | -17.7621 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -102.8261 | 3.6 | 1.57501 / 41.49 | element 5, asphere |
| 10 | -28.7961 | 4.4758 | air |  |
| 11 | -12.5451 | 1.6 | 1.6968 / 55.53 | element 6 |
| 12 | -144.4459 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.1639 | -1.3336E-04 | -2.082E-07 | -1.9217E-09 | 5.7442E-11 |
| 4 | -0.0675 | -8.6345E-05 | 2.7806E-07 | -2.0476E-09 | 7.3824E-11 |
| 9 | 0 | 3.4624E-05 | 1.0551E-07 | 1.9772E-09 | -1.1562E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.62 | mm | 0.0345 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.62 | mm | 0.0345 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.62 | mm | 0.0507 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 31.732),
  `bf_3` (calculated 68.8304). The patent means something else, or the number was misread.
