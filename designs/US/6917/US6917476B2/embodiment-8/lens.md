# Zoom lens, 6 elements, 5.8 to 17.4 mm, f/2.7 to 5.3

- lens: US6917476B2/embodiment-8
- source: US6917476B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 17.4
- f_number: 2.7 to 5.3
- half_field_deg: 32.8 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 5
aspheric surfaces. The focal length is 5.8 to 17.4 mm at f/2.7 to 5.3, with a half field of 32.8 to
11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.7 | 32.8 | 15.31 | 3.31 | 2.61 | 0.002252 |
| 2 | 9.6 | 3.5 | 20.6 | 7.28 | 7.19 | 2.41 | 0.000608 |
| 3 | 17.4 | 5.3 | 11.7 | 1.77 | 14.62 | 2.02 | 0.002277 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4107.78 | 0.7 | 1.83481 / 42.7 | element 1 |
| 2 | 6.869 | 1.7 | air |  |
| 3 | 16.029 | 1.8 | 1.76182 / 26.5 | element 2, asphere |
| 4 | -172.777 | d4 | air | asphere |
| 5 | infinity | 0.5 | air | stop |
| 6 | 6.254 | 1.8 | 1.58913 / 61.2 | element 3, asphere |
| 7 | -17.193 | 0.2 | air | asphere |
| 8 | 9.513 | 1.8 | 1.8061 / 40.9 | element 4 |
| 9 | 230.417 | 1.8 | 1.80518 / 25.4 | element 5 |
| 10 | 3.599 | d10 | air |  |
| 11 | 19.495 | 1.9 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -16.655 | d12 | air |  |
| 13 | infinity | 2 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.7856E-04 | 6.7897E-06 | 1.3E-07 |
| 4 | 0 | -4.654E-04 | 1.0007E-05 | -1.2476E-07 |
| 6 | 0 | -5.3913E-04 | 3.4168E-07 | -2.7454E-07 |
| 7 | 0 | 3.1635E-04 | -5.8681E-06 | 5.4646E-07 |
| 11 | 0 | -7.1737E-05 | 3.976E-06 | -6.2015E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 9.6 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.5 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.5 mm shorter than printed.
