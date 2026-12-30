# Zoom lens, 12 elements, 18.41 to 52 mm, f/3.6 to 5.9

- lens: US7307794B2/embodiment-7
- source: US7307794B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.41 to 52
- f_number: 3.6 to 5.9
- half_field_deg: 39 to 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and one
aspheric surface. The focal length is 18.41 to 52 mm at f/3.6 to 5.9, with a half field of 39 to
15.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 12, at the distance s12 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | s12 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.41 | 3.6 | 39 | 27.82 | 3.87 | 2.2 | 14.12 | 37.196338 |
| 2 | 52 | 5.9 | 15.3 | 2.5 | 15.79 | 14.12 | 2.2 | 62.519788 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.144 | 1.3 | 1.62299 / 58.2 | element 1 |
| 2 | 19.719 | 7.29 | air |  |
| 3 | 92.496 | 1.2 | 1.65265 / 59.1 | element 2 |
| 4 | 24.326 | 0.1 | 1.52972 / 42.7 | element 3 |
| 5 | 19.155 | 2.85 | air | asphere |
| 6 | 32.276 | 3.33 | 1.84678 / 23.8 | element 4 |
| 7 | 68.504 | d7 | air |  |
| 8 | 302.026 | 2.27 | 1.55552 / 43.5 | element 5 |
| 9 | -40.662 | 0.1 | air |  |
| 10 | 19.624 | 4.72 | 1.48749 / 70.2 | element 6 |
| 11 | -33.153 | 1.1 | 1.84666 / 23.8 | element 7 |
| 12 | -227.921 | d12 | air |  |
| 13 | -41.573 | 2.09 | 1.84666 / 23.8 | element 8 |
| 14 | -15.478 | 1 | 1.74711 / 43.2 | element 9 |
| 15 | 46.805 | d15 | air |  |
| 16 | 96.825 | 2.95 | 1.6831 / 48.3 | element 10 |
| 17 | -29.253 | 0.1 | air |  |
| 18 | -804.997 | 4.09 | 1.51601 / 50.3 | element 11 |
| 19 | -14.963 | 1 | 1.80518 / 25.4 | element 12 |
| 20 | -37.81 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.6706E-05 | -5.5801E-08 | 7.5773E-11 | -4.9406E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.41 | mm | 0.0736 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.19 | mm | 0.149 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 52 | mm | 0.208 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.52 | mm | 0.25 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts the variable diaphragm S 1.67 in front of surface 13. A second diaphragm FS
  of fixed size lies 0.2 in front of surface 8; its size is not printed.
