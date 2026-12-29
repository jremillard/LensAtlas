# Zoom lens, 10 elements, 36.05 to 68 mm, f/2.8 to 3.6

- lens: US5559636A/embodiment-1
- source: US5559636A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.05 to 68
- f_number: 2.8 to 3.6
- half_field_deg: 31.1 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and one aspheric surface. The focal length is 36.05 to 68 mm at f/2.8 to 3.6, with a half
field of 31.1 to 17.4 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36.05 | 2.8 | 31.1 | 3.37 | 9.69 | 8.490107 |
| 2 | 50 | 3.3 | 23.1 | 5.23 | 5.09 | 19.753219 |
| 3 | 68 | 3.6 | 17.4 | 7.13 | 1.71 | 33.746012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.027 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -97.101 | 0.1 | air |  |
| 3 | 43.933 | 4.4 | 1.7725 / 49.6 | element 2 |
| 4 | -53.358 | d4 | air |  |
| 5 | -23.481 | 1.2 | 1.83481 / 42.7 | element 3 |
| 6 | 33.049 | 4.53 | 1.80518 / 25.4 | element 4 |
| 7 | -144.624 | 3.45 | air |  |
| 8 | 29.362 | 7 | 1.48749 / 70.2 | element 5 |
| 9 | -14.587 | 1.5 | 1.80518 / 25.4 | element 6 |
| 10 | -22.137 | 0.19 | air |  |
| 11 | 94.096 | 3 | 1.6691 / 55.4 | element 7 |
| 12 | -62.289 | 1 | air | asphere |
| 13 | infinity | d13 | air | stop in the patent, stop |
| 14 | -49.102 | 3 | 1.80518 / 25.4 | 13 in the patent, element 8 |
| 15 | -24.857 | 1.88 | air | 14 in the patent |
| 16 | -33.569 | 1.3 | 1.834 / 37.2 | 15 in the patent, element 9 |
| 17 | -171.053 | 3.08 | air | 16 in the patent |
| 18 | -18.539 | 1.4 | 1.7725 / 49.6 | 17 in the patent, element 10 |
| 19 | -542.096 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 1.5943E-05 | 1.5268E-08 | 4.2536E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.05 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.79 | mm | 0.0792 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.78 | mm | 0.135 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
