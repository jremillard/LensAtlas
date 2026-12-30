# Zoom lens, 11 elements, 18.52 to 53 mm, f/3.6 to 5.8

- lens: US7307794B2/embodiment-6-lens-table-7
- source: US7307794B2
- example: Embodiment 6 lens table 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.52 to 53
- f_number: 3.6 to 5.8
- half_field_deg: 38.8 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 18.52 to 53 mm at f/3.6 to 5.8, with a half field of 38.8 to
14.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 11, at the distance s11 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | s11 | d14 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.52 | 3.6 | 38.8 | 26.71 | 3.7 | 2.2 | 15.77 | 37.537077 |
| 2 | 53 | 5.8 | 14.9 | 2.5 | 17.27 | 15.77 | 2.2 | 61.703892 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.301 | 1.3 | 1.62299 / 58.2 | element 1 |
| 2 | 16.981 | 8.08 | air |  |
| 3 | 113.962 | 1.2 | 1.60793 / 50.5 | element 2 |
| 4 | 19.814 | 1.98 | air | asphere |
| 5 | 31.47 | 3.26 | 1.80524 / 25.3 | element 3 |
| 6 | 75.522 | d6 | air |  |
| 7 | 117.936 | 2.51 | 1.52682 / 51.8 | element 4 |
| 8 | -38.752 | 0.1 | air |  |
| 9 | 20.698 | 3.9 | 1.48749 / 70.2 | element 5 |
| 10 | -36.164 | 1 | 1.84666 / 23.8 | element 6 |
| 11 | -153.476 | d11 | air |  |
| 12 | -46.578 | 2.06 | 1.80518 / 25.4 | element 7 |
| 13 | -16.588 | 1 | 1.73147 / 50.2 | element 8 |
| 14 | 43.771 | d14 | air |  |
| 15 | 132.973 | 2.93 | 1.603 / 59.9 | element 9 |
| 16 | -27.789 | 0.1 | air |  |
| 17 | -349.749 | 4.16 | 1.53664 / 45.9 | element 10 |
| 18 | -14.513 | 1 | 1.80518 / 25.4 | element 11 |
| 19 | -35.67 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.7053E-05 | -5.7717E-08 | 7.7623E-11 | -6.2272E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.52 | mm | 0.0741 | printed | lens table of Embodiment 6 lens table 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.54 | mm | 0.15 | printed | lens table of Embodiment 6 lens table 7 in text.md |
| f_2 | focal length | position 2 | 53 | mm | 0.212 | printed | lens table of Embodiment 6 lens table 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.75 | mm | 0.247 | printed | lens table of Embodiment 6 lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts the variable diaphragm S 1.5 in front of surface 12. A second diaphragm FS
  of fixed size lies 0.2 in front of surface 7; its size is not printed.
