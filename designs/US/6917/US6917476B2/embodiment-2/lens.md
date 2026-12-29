# Zoom lens, 6 elements, 5.4 to 10.8 mm, f/2.8 to 4.3

- lens: US6917476B2/embodiment-2
- source: US6917476B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 10.8
- f_number: 2.8 to 4.3
- half_field_deg: 32.7 to 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 5.4 to 10.8 mm at f/2.8 to 4.3, with a half field of 32.7 to
16.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 5.4 | 2.8 | 32.7 | 8.68 | 3.63 | 1.057962 |
| 2 | 7 | 3.2 | 25.5 | 5.72 | 5.39 | 1.058985 |
| 3 | 10.8 | 4.3 | 16.8 | 2.21 | 9.59 | 1.047444 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 5.042 | 1.81 | air |  |
| 3 | 17.702 | 1.8 | 1.80518 / 25.4 | element 2 |
| 4 | -743.297 | d4 | air | asphere |
| 5 | infinity | 0.67 | air | stop |
| 6 | 5.251 | 1.79 | 1.58913 / 61.2 | element 3, asphere |
| 7 | -12.603 | 0.2 | air |  |
| 8 | 6.893 | 1.35 | 1.83481 / 42.7 | element 4 |
| 9 | 13.571 | 0.8 | 1.84666 / 23.8 | element 5 |
| 10 | 3.252 | d10 | air |  |
| 11 | 33.574 | 2.05 | 1.58913 / 61.2 | element 6 |
| 12 | -10.021 | 1 | air | asphere |
| 13 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -5.665E-04 | 1.5992E-06 | -8.1846E-07 |
| 6 | 0 | -1.3781E-03 | -2.4555E-05 | 0 |
| 12 | 0 | 5.4022E-04 | -8.9341E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 7 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 10.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Back focus: the patent prints fB = 0.34 at all three positions. The table gives 1.06 mm behind the
  last surface, also at all three positions. It is not taken as an expected value.
- Stop: the text puts it 0.67 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.67 mm shorter than printed.
