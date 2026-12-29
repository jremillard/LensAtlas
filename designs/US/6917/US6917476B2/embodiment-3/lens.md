# Zoom lens, 5 elements, 7.25 to 20.64 mm, f/2.7 to 5.2

- lens: US6917476B2/embodiment-3
- source: US6917476B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.25 to 20.64
- f_number: 2.7 to 5.2
- half_field_deg: 32.9 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 7.25 to 20.64 mm at f/2.7 to 5.2, with a half field of 32.9
to 12.3 degrees. The table gives 3 positions.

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
| 1 | 7.25 | 2.7 | 32.9 | 16.25 | 4.8 | -0.00866 |
| 2 | 12.1 | 3.6 | 20.4 | 7.45 | 9.64 | -0.012218 |
| 3 | 20.64 | 5.2 | 12.3 | 2 | 18.17 | -0.019705 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.813 | 0.9 | 1.7725 / 49.6 | element 1 |
| 2 | 7.251 | 2.72 | air |  |
| 3 | 20.298 | 2.4 | 1.80518 / 25.4 | element 2, asphere |
| 4 | 83.771 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 7.327 | 2.5 | 1.72916 / 54.7 | element 3, asphere |
| 7 | -18.987 | 0.1 | air | asphere |
| 8 | 16.947 | 3.73 | 1.92286 / 21.3 | element 4 |
| 9 | 4.634 | d9 | air |  |
| 10 | 23.922 | 2.8 | 1.72916 / 54.7 | element 5 |
| 11 | -24.519 | 2.73 | air |  |
| 12 | infinity | 1.51 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.7398E-05 | -1.4171E-06 | 8.8E-08 |
| 4 | 0 | -2.1862E-04 | 5.1925E-07 | 0 |
| 6 | 0 | -3.2331E-04 | -5.4123E-06 | 9.9049E-08 |
| 7 | 0 | 2.8664E-04 | -4.7358E-06 | 6.8722E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.25 | mm | 0.029 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12.1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 20.64 | mm | 0.0826 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.7 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.7 mm shorter than printed.
