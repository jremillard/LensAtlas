# Zoom lens, 8 elements, 36.2 to 102.6 mm, f/4.5 to 5.8

- lens: US5434710A/embodiment-4
- source: US5434710A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 102.6
- f_number: 4.5 to 5.8
- half_field_deg: 32.5 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system comprising three lens
units". It has 8 elements and one aspheric surface. The focal length is 36.2 to 102.6 mm at f/4.5
to 5.8, with a half field of 32.5 to 12 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.5 | 32.5 | 43.72 | 8.7 | 53.007633 |
| 2 | 60 | 5.1 | not given | 17.82 | 5.88 | 71.73584 |
| 3 | 102.6 | 5.8 | 12 | 2 | 3.3 | 103.699895 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.248 | 2 | 1.7432 / 49.31 | element 1 |
| 2 | 38.191 | 5.32 | air |  |
| 3 | 297.036 | 1.8 | 1.713 / 53.84 | element 2 |
| 4 | 29.663 | 3.88 | air |  |
| 5 | 29.451 | 3.71 | 1.80518 / 25.43 | element 3 |
| 6 | 44.697 | d6 | air |  |
| 7 | 27.6 | 2.77 | 1.6968 / 55.52 | element 4 |
| 8 | 81.374 | 0.1 | air |  |
| 9 | 25.33 | 2.92 | 1.6583 / 57.33 | element 5 |
| 10 | 77.593 | 0.98 | air |  |
| 11 | -250.083 | 1 | 1.76182 / 26.55 | element 6 |
| 12 | 40.015 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 55.054 | 3.01 | 1.6935 / 53.23 | element 7 |
| 15 | -63.78 | 0.1 | air |  |
| 16 | 143.141 | 1.93 | 1.62012 / 49.66 | element 8 |
| 17 | 34.384 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 2.2929E-05 | 5.8241E-08 | 1.0216E-10 | 1.6065E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.02 | mm | 0.212 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 71.76 | mm | 0.287 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 102.6 | mm | 0.41 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 103.74 | mm | 0.415 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text says that the angle of view goes from 65 to 24 degrees.
