# Zoom lens, 10 elements, 8.1 to 28.76 mm, f/2.4 to 4.3

- lens: US6580565B2/embodiment-1
- source: US6580565B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 28.76
- f_number: 2.4 to 4.3
- half_field_deg: 31.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 10 elements and one
aspheric surface. The focal length is 8.1 to 28.76 mm at f/2.4 to 4.3, with a half field of 31.9 to
9.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 2.4 | 31.9 | 1.2 | 18.43 | 4.88 | 2.405643 |
| 2 | 17.5 | 3.3 | 15 | 6.34 | 7.64 | 11.5 | 2.405954 |
| 3 | 28.76 | 4.3 | 9.3 | 7.66 | 2.35 | 20.09 | 2.389466 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.982 | 4.57 | 1.48749 / 70.2 | element 1 |
| 2 | -334.408 | d2 | air |  |
| 3 | 49.23 | 1 | 1.834 / 37.2 | element 2 |
| 4 | 9.266 | 2.88 | air |  |
| 5 | -15.85 | 1 | 1.816 / 46.6 | element 3 |
| 6 | 23.775 | 3.16 | air |  |
| 7 | 36.32 | 2.07 | 1.80518 / 25.4 | element 4 |
| 8 | -36.32 | d8 | air |  |
| 9 | infinity | 0.9 | air | stop |
| 10 | 10.28 | 2.45 | 1.60311 / 60.7 | element 5 |
| 11 | -367.965 | 0.21 | air |  |
| 12 | 9.035 | 2.6 | 1.58913 / 61.2 | element 6 |
| 13 | -203.34 | 1.28 | 1.80518 / 25.4 | element 7 |
| 14 | 9.718 | 1.72 | air |  |
| 15 | 11.848 | 2.1 | 1.58913 / 61.2 | element 8, asphere |
| 16 | -80 | 0.9 | 1.6223 / 53.2 | element 9 |
| 17 | 8.072 | d17 | air |  |
| 18 | 15.06 | 2.95 | 1.48749 / 70.2 | element 10 |
| 19 | -34.119 | 1.5 | air |  |
| 20 | infinity | 2 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -6.4312E-04 | -1.1783E-05 | -1.638E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 17.5 | mm | 0.07 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 28.76 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.9 mm in front of surface 9 of the patent. It has its own row here,
  surface 9, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d8, is 0.9 mm shorter than printed.
