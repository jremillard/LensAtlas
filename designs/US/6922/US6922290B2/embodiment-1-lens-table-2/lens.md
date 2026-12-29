# Zoom lens, 6 elements, 39 to 138 mm, f/5.6 to 13.4

- lens: US6922290B2/embodiment-1-lens-table-2
- source: US6922290B2
- example: Embodiment 1 lens table 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 138
- f_number: 5.6 to 13.4
- half_field_deg: 28.5 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 39 to 138 mm at f/5.6 to 13.4, with a half field of 28.5 to
8.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39 | 5.6 | 28.5 | 12.63 | 9.573512 |
| 2 | 70 | 8 | 16.9 | 6.22 | 33.914169 |
| 3 | 138 | 13.4 | 8.9 | 2.25 | 87.280638 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.249 | 2.61 | 1.531 / 49 | element 1 |
| 2 | -2083.101 | 0.89 | air |  |
| 3 | -21.554 | 2.7 | 1.834 / 40.8 | element 2 |
| 4 | 36.559 | 1 | air |  |
| 5 | 25.219 | 3.25 | 1.48749 / 70.2 | element 3 |
| 6 | -25.219 | 4.2 | air |  |
| 7 | 51.821 | 2.86 | 1.58636 / 60.9 | element 4 |
| 8 | -27.081 | d8 | air | asphere |
| 9 | -108.594 | 2.5 | 1.58547 / 29.9 | element 5, asphere |
| 10 | -31.79 | 4.28 | air |  |
| 11 | -10.106 | 1.4 | 1.7725 / 49.6 | element 6 |
| 12 | -63.995 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 2.5024E-05 | 2.0745E-07 | 0 |
| 9 | 0 | 7.6493E-05 | 4.0648E-07 | 1.5E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.58 | mm | 0.0383 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.91 | mm | 0.136 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 138 | mm | 0.552 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 87.27 | mm | 0.349 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
