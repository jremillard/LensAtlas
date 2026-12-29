# Zoom lens, 10 elements, 39 to 216 mm, f/5.8 to 13.8

- lens: US6833963B2/embodiment-1
- source: US6833963B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 216
- f_number: 5.8 to 13.8
- half_field_deg: 28.2 to 5.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 39 to 216 mm at f/5.8 to 13.8, with a half field of 28.2 to
5.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 11, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 5.8 | 28.2 | 2.5 | 4.67 | 13.37 | 9.358128 |
| 2 | 90 | 8 | 13.1 | 13.15 | 1.5 | 7.01 | 35.179147 |
| 3 | 216 | 13.8 | 5.7 | 17.46 | 0.67 | 2.7 | 103.924797 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.05 | 1 | 1.69912 / 34.2 | element 1 |
| 2 | 100 | 2.63 | 1.8467 / 41.6 | element 2 |
| 3 | -46.344 | 0.1 | air |  |
| 4 | 62.475 | 3 | 1.497 / 81.6 | element 3 |
| 5 | -47.854 | d5 | air |  |
| 6 | -30.848 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 16.705 | 4.8 | 1.84666 / 23.8 | element 5 |
| 8 | 94.817 | d8 | air |  |
| 9 | 13.544 | 1.4 | 1.84666 / 23.8 | element 6 |
| 10 | 9.324 | 6.22 | 1.58636 / 60.9 | element 7 |
| 11 | -29.98 | d11 | air | asphere |
| 12 | -110.471 | 2.8 | 1.58547 / 29.9 | element 8, asphere |
| 13 | -29.129 | 4.14 | air |  |
| 14 | -9.916 | 1 | 1.74038 / 53.2 | element 9 |
| 15 | 200 | 2.1 | 1.84666 / 24.3 | element 10 |
| 16 | -234.464 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 6.566E-05 | 1.2786E-08 | 0 |
| 12 | 0 | 7.8841E-05 | 1.6927E-07 | 2.8749E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.35 | mm | 0.0374 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 90 | mm | 0.36 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.18 | mm | 0.141 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 216 | mm | 0.864 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 103.8 | mm | 0.415 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
