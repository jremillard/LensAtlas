# Zoom lens, 6 elements, 23.5 to 64 mm, f/5.6 to 9.8

- lens: US6268965B1/embodiment-3
- source: US6268965B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.5 to 64
- f_number: 5.6 to 9.8
- half_field_deg: 35.7 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 6
elements and 2 aspheric surfaces. The focal length is 23.5 to 64 mm at f/5.6 to 9.8, with a half
field of 35.7 to 15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 23.5 | 5.6 | 35.7 | 6.97 | 6.203806 |
| 2 | 45 | 7.2 | 20.8 | 2.77 | 24.328059 |
| 3 | 64 | 9.8 | 15 | 1.41 | 40.324515 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.836 | 1 | 1.8111 / 46.2 | element 1 |
| 2 | -33.392 | 0.2 | air |  |
| 3 | 12.881 | 3.23 | 1.48749 / 70.2 | element 2 |
| 4 | -8.344 | 1 | 1.82902 / 34.9 | element 3 |
| 5 | -40.082 | 0.99 | air |  |
| 6 | 34.752 | 2.24 | 1.73077 / 40.5 | element 4 |
| 7 | -12.414 | 0.8 | air | asphere |
| 8 | infinity | d8 | air | stop in the patent, stop |
| 9 | -98.529 | 2.13 | 1.58547 / 29.9 | 8 in the patent, element 5, asphere |
| 10 | -31.76 | 3.46 | air | 9 in the patent |
| 11 | -7.143 | 1.2 | 1.835 / 44.8 | 10 in the patent, element 6 |
| 12 | -35.542 | d12 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 2.062E-04 | -1.183E-06 | 3.374E-08 |
| 9 | 0 | 2.282E-04 | -6.828E-07 | 7.02E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.5 | mm | 0.094 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.19 | mm | 0.0248 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.26 | mm | 0.097 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.24 | mm | 0.161 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A8 of surface 7: the patent prints -3.374e-08. With that number rays don't focus. With the
  opposite sign they do, at all positions, so the printed number is a misprint and 3.374e-08 is
  used.
