# Zoom lens, 6 elements, 39 to 136 mm, f/5.6 to 13.4

- lens: US6922290B2/embodiment-1
- source: US6922290B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 136
- f_number: 5.6 to 13.4
- half_field_deg: 28.5 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 39 to 136 mm at f/5.6 to 13.4, with a half field of 28.5 to 9
degrees. The table gives 3 positions.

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
| 1 | 39 | 5.6 | 28.5 | 14.41 | 8.371621 |
| 2 | 70 | 8 | 17 | 7.01 | 33.791516 |
| 3 | 136 | 13.4 | 9 | 2.5 | 87.800421 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.845 | 2.3 | 1.51446 / 53.6 | element 1 |
| 2 | 151.078 | 1.12 | air |  |
| 3 | -21.871 | 3 | 1.847 / 40.8 | element 2 |
| 4 | 58.683 | 1.64 | air |  |
| 5 | 35.149 | 2.81 | 1.48749 / 70.2 | element 3 |
| 6 | -23.433 | 2.63 | air |  |
| 7 | 91.195 | 2.86 | 1.58913 / 61.2 | element 4 |
| 8 | -27.441 | d8 | air | asphere |
| 9 | -55.136 | 2.53 | 1.58547 / 29.9 | element 5, asphere |
| 10 | -30.148 | 4.88 | air |  |
| 11 | -10.222 | 1.4 | 1.71974 / 53.4 | element 6 |
| 12 | -45.788 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 2.3553E-05 | 1.7494E-07 | 0 |
| 9 | 0 | 6.7375E-05 | 3.411E-07 | 1.2E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.37 | mm | 0.0335 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.76 | mm | 0.135 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 136 | mm | 0.544 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 87.82 | mm | 0.351 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
