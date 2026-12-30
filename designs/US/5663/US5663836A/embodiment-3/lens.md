# Zoom lens, 5 elements, 35 to 70 mm, f/5.52 to 8

- lens: US5663836A/embodiment-3
- source: US5663836A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 5.52 to 8
- half_field_deg: 31.68 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 5 elements and 2 aspheric surfaces. The focal length is 35 to 70 mm at f/5.52 to
8, with a half field of 31.68 to 17.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 35 | 5.52 | 31.68 | 25.379 | 45.606058 |
| 2 | 49.5 | 6.54 | 23.575 | 12.385 | 56.630396 |
| 3 | 70 | 8 | 17.15 | 3.2 | 72.21593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.869 | 1.76 | 1.66672 / 48.32 | element 1 |
| 2 | 14.03 | 6.35 | air |  |
| 3 | 25.472 | 3.03 | 1.80518 / 25.43 | element 2 |
| 4 | 38.524 | d4 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 16.275 | 8.76 | 1.56907 / 71.3 | element 3 |
| 7 | -17.251 | 1.5 | 1.59551 / 39.21 | element 4 |
| 8 | 199.654 | 6.18 | air |  |
| 9 | -50.712 | 1.76 | 1.63854 / 55.38 | element 5, asphere |
| 10 | -71.053 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.3599E-05 | -4.3293E-08 | -1.8507E-10 | 0 |
| 9 | 0.6364 | -6.2409E-05 | -1.1008E-07 | -9.4972E-09 | 8.8123E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.6 | mm | 0.182 | printed | lens table of Embodiment 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.68 deg, position 1 | 5.953 | mm | 0.119 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.6 | mm | 0.226 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.2 | mm | 0.289 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 20.83). The
  patent means something else, or the number was misread.
