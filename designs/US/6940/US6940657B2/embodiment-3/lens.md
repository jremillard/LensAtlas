# Zoom lens, 6 elements, 28.94 to 67.71 mm, f/4.8 to 10.2

- lens: US6940657B2/embodiment-3
- source: US6940657B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.94 to 67.71
- f_number: 4.8 to 10.2
- half_field_deg: 36.43 to 17.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 28.94 to 67.71 mm at f/4.8 to 10.2, with a half field of 36.43 to
17.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 28.94 | 4.8 | 36.43 | 1.42 | 7.83 | 8.323232 |
| 2 | 44.28 | 7 | 25.47 | 4.33 | 4.4 | 19.883474 |
| 3 | 67.71 | 10.2 | 17.45 | 6.97 | 1.97 | 36.940943 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.041 | 1 | 1.71736 / 29.52 | element 1 |
| 2 | -56.536 | 0.15 | air |  |
| 3 | 24.352 | 2.86 | 1.51633 / 64.14 | element 2 |
| 4 | -24.352 | d4 | air |  |
| 5 | infinity | 2.91 | air | stop |
| 6 | -14.029 | 3.3 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -12.581 | 0.39 | air |  |
| 8 | -20.32 | 4.31 | 1.56883 / 56.36 | element 4 |
| 9 | -9.608 | d9 | air |  |
| 10 | -350.64 | 2.34 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -162 | 3.26 | air | asphere |
| 12 | -12.204 | 1.5 | 1.7859 / 44.2 | element 6 |
| 13 | 456.758 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 1.7132 | -2.8908E-04 | -8.3638E-06 | 1.816E-07 | -8.0277E-09 |
| 10 | 0 | -2.9619E-05 | -8.0805E-08 | -9.2212E-10 | 7.0795E-11 |
| 11 | 0 | -1.1805E-04 | 9.7094E-08 | -9.6707E-09 | 9.4618E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.94 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 44.28 | mm | 0.177 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 67.71 | mm | 0.271 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
