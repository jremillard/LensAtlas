# Zoom lens, 8 elements, 8 to 38 mm, f/2.8 to 4.9

- lens: US6975461B2/embodiment-1
- source: US6975461B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 38
- f_number: 2.8 to 4.9
- half_field_deg: 31.5 to 6.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 8 to 38 mm at f/2.8 to 4.9, with a half field of 31.5 to 6.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.8 | 31.5 | 0.6 | 24.9 | 5.22 | 0.805185 |
| 2 | 18 | 3.5 | 14.3 | 8.06 | 11.88 | 11.09 | 0.807039 |
| 3 | 38 | 4.9 | 6.9 | 11.43 | 1.94 | 22.34 | 0.809825 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.473 | 3.38 | 1.43875 / 95 | element 1, asphere |
| 2 | -113.217 | d2 | air |  |
| 3 | 86.212 | 0.9 | 1.883 / 40.8 | element 2 |
| 4 | 8.44 | 3.31 | air |  |
| 5 | -20.703 | 0.8 | 1.7725 / 49.6 | element 3 |
| 6 | 59.19 | 0.62 | air |  |
| 7 | 21.371 | 2.59 | 1.76182 / 26.5 | element 4 |
| 8 | -44.775 | d8 | air |  |
| 9 | infinity | 0.97 | air | stop |
| 10 | 10.661 | 2.97 | 1.497 / 81.6 | element 5, asphere |
| 11 | -24.72 | 0.1 | air | asphere |
| 12 | 7.605 | 2.8 | 1.497 / 81.6 | element 6 |
| 13 | 10.736 | 1.44 | 1.84666 / 23.8 | element 7 |
| 14 | 5.307 | d14 | air |  |
| 15 | 19.733 | 2.8 | 1.6968 / 55.5 | element 8 |
| 16 | infinity | 5.64 | air |  |
| 17 | infinity | 1.6 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.4325E-06 | -2.5463E-08 | 0 |
| 10 | 0 | -1.4676E-04 | -2.946E-07 | -1.391E-07 |
| 11 | 0 | 7.6053E-06 | -6.2878E-07 | -1.1514E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 38 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.97 mm in front of surface 9 of the patent. It has its own row here,
  surface 9, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d8, is 0.97 mm shorter than printed.
