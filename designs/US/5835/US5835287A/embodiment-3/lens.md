# Zoom lens, 4 elements, 32.082 to 49.038 mm, f/7.7 to 9.5

- lens: US5835287A/embodiment-3
- source: US5835287A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.082 to 49.038
- f_number: 7.7 to 9.5
- half_field_deg: 35.41 to 23.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 4
elements and one aspheric surface. The focal length is 32.082 to 49.038 mm at f/7.7 to 9.5, with a
half field of 35.41 to 23.42 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d5 | d9 |
|---|---|---|---|---|---|---|
| 1 | 32.082 | 7.7 | 35.405 | 20.397 | 17.101 | 29.013296 |
| 2 | 41.504 | 8.6 | 27.365 | 12.307 | 8.657 | 37.435708 |
| 3 | 49.038 | 9.5 | 23.42 | 8.428 | 2.785 | 43.291136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.3461 | 1.512 | 1.6228 / 56.93 | element 1 |
| 2 | 43.096 | d2 | air |  |
| 3 | 34.0673 | 2.52 | 1.618 / 63.38 | element 2 |
| 4 | -95.4071 | 1.26 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 14.5452 | 5.04 | 1.48749 / 70.45 | element 3 |
| 7 | 95.309 | 3.39 | air |  |
| 8 | 35.8118 | 1.63 | 1.58518 / 30.24 | element 4, asphere |
| 9 | 14.9871 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -8.54639E-05 | 4.11519E-07 | -9.25743E-09 | 4.73695E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.082 | mm | 0.128 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28.991 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 41.504 | mm | 0.166 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.407 | mm | 0.15 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 49.038 | mm | 0.196 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.256 | mm | 0.173 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
