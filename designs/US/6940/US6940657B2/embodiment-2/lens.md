# Zoom lens, 6 elements, 28.94 to 77.3 mm, f/4.8 to 11.2

- lens: US6940657B2/embodiment-2
- source: US6940657B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.94 to 77.3
- f_number: 4.8 to 11.2
- half_field_deg: 36.37 to 15.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 28.94 to 77.3 mm at f/4.8 to 11.2, with a half field of 36.37 to 15.44
degrees. The table gives 3 positions.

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
| 1 | 28.94 | 4.8 | 36.37 | 1.46 | 7.99 | 8.284934 |
| 2 | 47.35 | 7.5 | 24.05 | 4.73 | 4.13 | 22.249956 |
| 3 | 77.3 | 11.2 | 15.44 | 9.42 | 1.5 | 42.516896 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.117 | 1 | 1.72825 / 28.46 | element 1 |
| 2 | -54.756 | 0.15 | air |  |
| 3 | 26.52 | 2.86 | 1.51823 / 58.9 | element 2 |
| 4 | -26.512 | d4 | air |  |
| 5 | infinity | 3 | air | stop |
| 6 | -13.536 | 3.3 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -12.241 | 0.42 | air |  |
| 8 | -21.466 | 4.231 | 1.56883 / 56.36 | element 4 |
| 9 | -9.718 | d9 | air |  |
| 10 | -336.211 | 2.35 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -162 | 3.26 | air | asphere |
| 12 | -12.253 | 1.5 | 1.7859 / 44.2 | element 6 |
| 13 | 472.033 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 1.4149 | -3.0509E-04 | -4.383E-06 | -9.8385E-08 | 3.0131E-10 |
| 10 | 0 | -2.7032E-05 | -4.1339E-07 | 7.1629E-09 | 1.9807E-11 |
| 11 | 0 | -1.1634E-04 | -2.3273E-07 | -2.107E-09 | 5.3586E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.94 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 47.35 | mm | 0.189 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 77.3 | mm | 0.309 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
