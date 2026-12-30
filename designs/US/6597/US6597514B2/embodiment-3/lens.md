# Zoom lens, 7 elements, 28.98 to 77.2 mm, f/5.79 to 9.64

- lens: US6597514B2/embodiment-3
- source: US6597514B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.98 to 77.2
- f_number: 5.79 to 9.64
- half_field_deg: 37.05 to 15.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 7 elements
and one aspheric surface. The focal length is 28.98 to 77.2 mm at f/5.79 to 9.64, with a half field
of 37.05 to 15.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 28.98 | 5.79 | 37.05 | 14.255 | 5.924679 |
| 2 | 50.51 | 8.1 | 23.45 | 6.334 | 28.272751 |
| 3 | 77.2 | 9.64 | 15.78 | 2.65 | 55.975089 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.063 | 1.58 | 1.834 / 37.16 | element 1 |
| 2 | -360.0147 | 0.23 | air |  |
| 3 | 40.7019 | 6.07 | 1.51633 / 64.14 | element 2 |
| 4 | -58.4898 | 0.95 | air |  |
| 5 | -101.5871 | 2.3 | 1.52542 / 55.78 | element 3, asphere |
| 6 | -49.3362 | 0.5 | air |  |
| 7 | 26.0142 | 4.1 | 1.48749 / 70.23 | element 4 |
| 8 | -16.7985 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -66.6079 | 3 | 1.51633 / 64.14 | element 5 |
| 11 | -21.192 | 0.3 | air |  |
| 12 | -35.8397 | 1.4 | 1.53172 / 48.84 | element 6 |
| 13 | -97.3173 | 4.15 | air |  |
| 14 | -13.5576 | 1.72 | 1.713 / 53.87 | element 7 |
| 15 | -465.998 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -7.7905E-05 | -3.3674E-07 | -4.0634E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50.51 | mm | 0.202 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.917 | mm | 0.0237 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.246 | mm | 0.113 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.917 | mm | 0.224 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
