# Zoom lens, 9 elements, 5.12 to 48.09 mm, f/2.74 to 5.6

- lens: US8649106B2/embodiment-1
- source: US8649106B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.12 to 48.09
- f_number: 2.74 to 5.6
- half_field_deg: 39.64 to 4.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the zoom lens". It has 9 elements and 2 aspheric surfaces. The focal length is 5.12 to 48.09 mm
at f/2.74 to 5.6, with a half field of 39.64 to 4.62 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 2.74 | 39.64 | 0.8 | 24.44 | 2.36 | 7.09 |
| 2 | 22.93 | 3.79 | 9.59 | 16.28 | 5.98 | 6.17 | 12.54 |
| 3 | 36.86 | 4.73 | 6.02 | 18.12 | 2.36 | 15.02 | 14.37 |
| 4 | 48.09 | 5.6 | 4.62 | 19.15 | 1.53 | 25.63 | 12.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.795 | 4.36 | 1.7725 / 49.6 | element 1 |
| 2 | -108.45 | 1 | 1.84666 / 23.8 | element 2 |
| 3 | 127.297 | d3 | air |  |
| 4 | 96.083 | 0.9 | 1.883 / 40.8 | element 3 |
| 5 | 7.531 | 4.44 | air |  |
| 6 | -18.279 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 39.018 | 0.4 | air |  |
| 8 | 21.058 | 1.81 | 1.92286 / 18.9 | element 5 |
| 9 | -187.42 | d9 | air |  |
| 10 | infinity | 1.1 | air |  |
| 11 | 6.79 | 2.69 | 1.59201 / 67 | element 6, asphere |
| 12 | -28.893 | 1.9 | air | asphere |
| 13 | 47.938 | 0.7 | 1.84666 / 23.8 | element 7 |
| 14 | 6.029 | 0.62 | air |  |
| 15 | 10.442 | 1.74 | 1.69895 / 30.1 | element 8 |
| 16 | 101.799 | 0.6 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 17.191 | 1.91 | 1.48749 / 70.2 | element 9 |
| 19 | -400 | d19 | air |  |
| 20 | infinity | 0.8 | 1.49831 / 65.1 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -1.10479 | 1.63437E-04 | 6.23338E-07 |
| 12 | 0 | 1.28365E-04 | -9.92006E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.63 | mm | 0.0345 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.64 deg, position 1 | 3.5 | mm | 0.07 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 22.93 | mm | 0.0917 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.08 | mm | 0.0563 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 36.86 | mm | 0.147 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.9 | mm | 0.0636 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 48.09 | mm | 0.192 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 14.13 | mm | 0.0565 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
