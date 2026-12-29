# Zoom lens, 5 elements, 5.7 to 14.3 mm, f/2.7 to 4.8

- lens: US6917476B2/embodiment-5
- source: US6917476B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.7 to 14.3
- f_number: 2.7 to 4.8
- half_field_deg: 32.9 to 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 5.7 to 14.3 mm at f/2.7 to 4.8, with a half field of 32.9 to
14.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.7 | 2.7 | 32.9 | 10.38 | 3.14 | 2.696344 |
| 2 | 9 | 3.5 | 21.7 | 5.47 | 6.99 | 2.696084 |
| 3 | 14.3 | 4.8 | 14.1 | 2.33 | 13.17 | 2.694351 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.171 | 0.9 | 1.7725 / 49.6 | element 1 |
| 2 | 4.553 | 1.7 | air |  |
| 3 | 8.879 | 1.6 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 13.209 | d4 | air | asphere |
| 5 | infinity | 0.67 | air | stop |
| 6 | 4.433 | 2 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -18.477 | 0.2 | air | asphere |
| 8 | 7.137 | 1 | 1.92286 / 21.3 | element 4 |
| 9 | 3.193 | d9 | air |  |
| 10 | 75.707 | 2 | 1.58913 / 61.2 | element 5 |
| 11 | -10.659 | 0.8 | air |  |
| 12 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.3561E-04 | 2.2557E-05 | -7.8955E-07 |
| 4 | 0 | -1.6518E-03 | 3.8674E-05 | -2.4551E-06 |
| 6 | 0 | -1.2186E-03 | -1.5219E-05 | 0 |
| 7 | 0 | 8.2006E-04 | 2.0843E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.7 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.7 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.7 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 14.3 | mm | 0.0572 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.7 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.67 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.67 mm shorter than printed.
