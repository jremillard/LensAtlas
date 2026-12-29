# Zoom lens, 9 elements, 7.9 to 28.84 mm, f/2.5 to 4.7

- lens: US6580565B2/embodiment-4
- source: US6580565B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.9 to 28.84
- f_number: 2.5 to 4.7
- half_field_deg: 31.7 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 7.9 to 28.84 mm at f/2.5 to 4.7, with a half field of 31.7 to
9.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 7.9 | 2.5 | 31.7 | 2.59 | 20.03 | 3.38 | 0.009796 |
| 2 | 17 | 3.4 | 14.9 | 8.06 | 7.37 | 10 | 0.023748 |
| 3 | 28.84 | 4.7 | 9.1 | 9.36 | 1.76 | 19.09 | 0.02551 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.519 | 3.53 | 1.48749 / 70.2 | element 1 |
| 2 | -62.636 | d2 | air |  |
| 3 | -42.571 | 1 | 1.83481 / 42.7 | element 2 |
| 4 | 12.31 | 1.94 | air |  |
| 5 | -37.949 | 1 | 1.804 / 46.6 | element 3 |
| 6 | 25.808 | 2.12 | air |  |
| 7 | 25.213 | 2.18 | 1.80518 / 25.4 | element 4 |
| 8 | -51.563 | d8 | air |  |
| 9 | infinity | 0.9 | air | stop |
| 10 | 14.393 | 1.99 | 1.6516 / 58.5 | element 5 |
| 11 | -78.019 | 0.64 | air |  |
| 12 | 9.487 | 3.43 | 1.58913 / 61.2 | element 6 |
| 13 | -32.644 | 4.13 | 1.80518 / 25.4 | element 7 |
| 14 | 9.2 | 1.7 | air |  |
| 15 | 11.263 | 1.77 | 1.58913 / 61.2 | element 8, asphere |
| 16 | 9.781 | d16 | air |  |
| 17 | 82.36 | 2.14 | 1.64769 / 33.8 | element 9 |
| 18 | -17.715 | 3.5 | air |  |
| 19 | infinity | 2 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -7.1354E-04 | -1.0653E-05 | -3.4551E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.9 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 28.84 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.9 mm in front of surface 9 of the patent. It has its own row here,
  surface 9, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d8, is 0.9 mm shorter than printed.
