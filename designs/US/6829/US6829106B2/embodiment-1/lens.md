# Zoom lens, 9 elements, 28.5 to 170.11 mm, f/5.6 to 13.5

- lens: US6829106B2/embodiment-1
- source: US6829106B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.5 to 170.11
- f_number: 5.6 to 13.5
- half_field_deg: 36 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "High zoom-ratio zoom lens system". It has 9
elements and 4 aspheric surfaces. The focal length is 28.5 to 170.11 mm at f/5.6 to 13.5, with a
half field of 36 to 7.2 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 28.5 | 5.6 | 36 | 2.4 | 2.8 | 12.24 | 8.201875 |
| 2 | 69.91 | 11.3 | 17.4 | 4.32 | 2.8 | 3.62 | 46.766272 |
| 3 | 114.09 | 9.4 | 10.5 | 16.36 | 0.2 | 4.07 | 52.551705 |
| 4 | 170.11 | 13.5 | 7.2 | 17.45 | 0.2 | 1.99 | 86.154427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.203 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | -36.484 | 0.1 | air |  |
| 3 | 31.99 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | -49.626 | d4 | air |  |
| 5 | -14.212 | 1 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 12.523 | 0.21 | air |  |
| 7 | 13.781 | 2.16 | 1.84666 / 23.8 | element 4 |
| 8 | 48.506 | d8 | air |  |
| 9 | 12.033 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 8.5 | 3.28 | 1.48749 / 70.2 | element 6 |
| 11 | -35.964 | 0.1 | air | asphere |
| 12 | 24.204 | 2.4 | 1.48749 / 70.2 | element 7 |
| 13 | -21.85 | d13 | air |  |
| 14 | -104.12 | 3.38 | 1.58547 / 29.9 | element 8, asphere |
| 15 | -19.669 | 2.88 | air | asphere |
| 16 | -9.498 | 1.4 | 1.72916 / 54.7 | element 9 |
| 17 | 347.877 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 7.7348E-05 | 3.9897E-07 | -3.6166E-09 |
| 11 | 0 | 1.0069E-04 | 9.2198E-07 | -1.1116E-08 |
| 14 | 0 | -1.1027E-05 | 2.1498E-06 | 2.938E-09 |
| 15 | 0 | -7.9575E-05 | 1.7994E-06 | 4.2939E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.2 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 69.91 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.79 | mm | 0.187 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 114.09 | mm | 0.456 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.66 | mm | 0.211 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 170.11 | mm | 0.68 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 86.45 | mm | 0.346 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- This is Table 1 of the patent. It was filed as embodiment 5 before, by mistake.
