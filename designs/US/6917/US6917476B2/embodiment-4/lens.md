# Zoom lens, 5 elements, 8 to 24.03 mm, f/2.7 to 5.3

- lens: US6917476B2/embodiment-4
- source: US6917476B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 24.03
- f_number: 2.7 to 5.3
- half_field_deg: 30.4 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 8 to 24.03 mm at f/2.7 to 5.3, with a half field of 30.4 to
10.6 degrees. The table gives 3 positions.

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
| 1 | 8 | 2.7 | 30.4 | 17.29 | 4.92 | -0.001345 |
| 2 | 12.5 | 3.4 | 19.8 | 9.04 | 8.97 | -0.00072 |
| 3 | 24.03 | 5.3 | 10.6 | 2 | 19.37 | -0.012634 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.725 | 0.9 | 1.83481 / 42.7 | element 1 |
| 2 | 7.646 | 2.17 | air |  |
| 3 | 13.231 | 2.4 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 25.272 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 7.11 | 2.5 | 1.7725 / 49.6 | element 3, asphere |
| 7 | -28.219 | 0.2 | air |  |
| 8 | 18.266 | 3.5 | 1.92286 / 21.3 | element 4, asphere |
| 9 | 4.88 | d9 | air |  |
| 10 | 30.098 | 2.8 | 1.6968 / 55.5 | element 5 |
| 11 | -21.514 | 2.95 | air |  |
| 12 | infinity | 1.51 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.8427E-05 | -1.6679E-06 | 4.3529E-08 |
| 4 | 0 | -2.387E-04 | -6.2834E-07 | 0 |
| 6 | 0 | -1.1983E-04 | -2.584E-06 | 0 |
| 8 | 0 | -4.5509E-04 | -8.646E-06 | 1.636E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 12.5 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 24.03 | mm | 0.0961 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.7 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.7 mm shorter than printed.
