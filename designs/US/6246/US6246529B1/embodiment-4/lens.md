# Zoom lens, 12 elements, 20.6 to 34 mm, f/4

- lens: US6246529B1/embodiment-4
- source: US6246529B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20.6 to 34
- f_number: 4
- half_field_deg: 47.8 to 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle zoom lens system". It
has 12 elements and one aspheric surface. The focal length is 20.6 to 34 mm at f/4, with a half
field of 47.8 to 32.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d10 | d22 |
|---|---|---|---|---|---|---|
| 1 | 20.6 | 4 | 47.8 | 14.062 | 8.363 | 36.900497 |
| 2 | 34 | 4 | 32.7 | 1.2 | 1.4 | 53.809086 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.801 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 18.154 | 7.124 | air |  |
| 3 | 78.507 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 22.601 | 0.28 | 1.53256 / 45.9 | element 3 |
| 5 | 18 | 8.542 | air | asphere |
| 6 | 35.566 | 3.141 | 1.84666 / 23.8 | element 4 |
| 7 | 85.56 | d7 | air |  |
| 8 | 55.294 | 4.011 | 1.51742 / 52.4 | element 5 |
| 9 | -21.335 | 1.5 | 1.804 / 46.6 | element 6 |
| 10 | -64.253 | d10 | air |  |
| 11 | infinity | 1.612 | air | stop in the patent, stop |
| 12 | 407.25 | 2.868 | 1.60323 / 42.3 | 11 in the patent, element 7 |
| 13 | -29.307 | 0.434 | air | 12 in the patent |
| 14 | 25.32 | 4.663 | 1.48749 / 70.2 | 13 in the patent, element 8 |
| 15 | -24.578 | 1.5 | 1.834 / 37.2 | 14 in the patent, element 9 |
| 16 | 120.988 | 10.768 | air | 15 in the patent |
| 17 | 59.183 | 1.5 | 1.84666 / 23.8 | 16 in the patent, element 10 |
| 18 | 24.867 | 1.7 | air | 17 in the patent |
| 19 | -91.377 | 2.579 | 1.58913 / 61.2 | 18 in the patent, element 11 |
| 20 | -25.913 | 0.1 | air | 19 in the patent |
| 21 | -125.617 | 2.112 | 1.58913 / 61.2 | 20 in the patent, element 12 |
| 22 | -47.568 | d22 | air | 21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -9.379E-06 | -2.702E-08 | -5.875E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.9 | mm | 0.148 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.81 | mm | 0.215 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
