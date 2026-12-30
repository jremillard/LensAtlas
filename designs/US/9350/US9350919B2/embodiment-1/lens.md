# Zoom lens, 9 elements, 2.64 to 6.14 mm, f/1.23 to 1.83

- lens: US9350919B2/embodiment-1
- source: US9350919B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.64 to 6.14
- f_number: 1.23 to 1.83
- half_field_deg: 70.6 to 28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Image pickup apparatus". It has 9 elements
and 4 aspheric surfaces. The focal length is 2.64 to 6.14 mm at f/1.23 to 1.83, with a half field of
70.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 2.64 | 1.23 | 70.6 | 15.76 | 4.53 | 2.18 | 1.103342 |
| 2 | 4.39 | 1.48 | 39.8 | 6.9 | 2.33 | 4.38 | 1.107166 |
| 3 | 6.14 | 1.83 | 28 | 4.35 | 0.13 | 6.58 | 1.108253 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.984 | 0.9 | 2.001 / 29.1 | element 1 |
| 2 | 7.082 | 6.36 | air |  |
| 3 | -20.976 | 0.6 | 1.6968 / 55.5 | element 2 |
| 4 | 44.586 | 0.9 | air |  |
| 5 | 29.567 | 0.7 | 1.7725 / 49.6 | element 3 |
| 6 | 13.3 | 2.26 | 1.94595 / 18 | element 4 |
| 7 | 64.812 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 9.377 | 3.2 | 1.55332 / 71.7 | element 5, asphere |
| 10 | 51.911 | 0.15 | air | asphere |
| 11 | 10.382 | 3.08 | 1.497 / 81.5 | element 6 |
| 12 | -27.191 | 0.15 | air |  |
| 13 | 10.542 | 2.62 | 1.497 / 81.5 | element 7 |
| 14 | -70.63 | 0.6 | 1.84666 / 23.8 | element 8 |
| 15 | 5.744 | 1.37 | air |  |
| 16 | 7.394 | 2.52 | 1.76802 / 49.2 | element 9, asphere |
| 17 | 77.541 | d17 | air | asphere |
| 18 | infinity | 2 | 1.52 / 61.4 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | -0.655588 | 8.07646E-05 | 4.93643E-06 | -1.50086E-07 | 3.21825E-09 | 9.00619E-22 |
| 10 | 28.9983 | 2.93716E-04 | 7.328E-06 | -2.53707E-07 | 6.12086E-09 | 0 |
| 16 | 0 | 2.97811E-04 | 6.6572E-07 | -1.50538E-07 | 5.97715E-09 | 0 |
| 17 | 0 | 7.29586E-04 | 5.07932E-06 | -3.26314E-07 | 2.16244E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.64 | mm | 0.0106 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.6 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 70.6 deg, position 1 | 3 | mm | 0.06 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 4.39 | mm | 0.0176 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 6.14 | mm | 0.0246 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
