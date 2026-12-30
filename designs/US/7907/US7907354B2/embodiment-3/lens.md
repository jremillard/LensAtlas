# Zoom lens, 15 elements, 10.51 to 107.09 mm, f/2.9 to 6.21

- lens: US7907354B2/embodiment-3
- source: US7907354B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: 2.9 to 6.21
- half_field_deg: 40.36 to 4.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped with the
zoom lens and method for forming an image of an object and varying a focal length". It has 15
elements and 3 aspheric surfaces. The focal length is 10.51 to 107.09 mm at f/2.9 to 6.21, with a
half field of 40.36 to 4.44 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d26 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.51 | 2.9 | 40.36 | 1.3 | 20.5853 | 4.5899 | 3.1992 | 0.492553 |
| 2 | 29.59 | 4.28 | 15.495 | 14.048 | 8.5728 | 2.4367 | 19.683 | 0.484679 |
| 3 | 70 | 5.48 | 6.725 | 28.1713 | 3.7159 | 1.3872 | 32.9338 | 0.475883 |
| 4 | 107.09 | 6.21 | 4.44 | 33.1027 | 1.3 | 0.8 | 40.726 | 0.468612 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.8584 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 43.369 | 4.56 | 1.497 / 81.54 | element 2 |
| 3 | -250.2897 | 0.5 | air |  |
| 4 | 49.1404 | 2.64 | 1.64 / 60.08 | element 3 |
| 5 | 145.1012 | d5 | air |  |
| 6 | 574.1936 | 1 | 1.80139 / 45.45 | element 4 |
| 7 | 11.8722 | 3.35 | air | asphere |
| 8 | -44.97 | 0.85 | 1.7725 / 49.6 | element 5 |
| 9 | 24.2316 | 0.1 | air |  |
| 10 | 20.8095 | 3.35 | 1.84666 / 23.78 | element 6 |
| 11 | -28.2094 | 0.45 | air |  |
| 12 | -21.5065 | 0.85 | 1.741 / 52.64 | element 7 |
| 13 | 92.5972 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 16.4245 | 2.44 | 1.603 / 65.44 | element 8 |
| 16 | -40.0579 | 0.11 | air |  |
| 17 | 20.3064 | 2.52 | 1.497 / 81.54 | element 9 |
| 18 | -20.4497 | 1.11 | 1.883 / 40.76 | element 10 |
| 19 | 31.8075 | 3.73 | air |  |
| 20 | -9.4576 | 1 | 1.8061 / 40.73 | element 11 |
| 21 | -12.0696 | d21 | air | asphere |
| 22 | 19.2728 | 4.19 | 1.61881 / 63.85 | element 12 |
| 23 | -23.7232 | 0.5 | air | asphere |
| 24 | 19.5475 | 3.29 | 1.603 / 65.44 | element 13 |
| 25 | -20.4929 | 1.33 | 1.7725 / 49.6 | element 14 |
| 26 | 13.6192 | d26 | air |  |
| 27 | 28.8951 | 1.97 | 1.497 / 81.54 | element 15 |
| 28 | 53.6399 | 8.5444 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.12 |  |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 32 | infinity | 0.4 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.3454 | -4.5438E-05 | -4.7295E-07 | 1.9516E-09 | -7.3608E-11 |
| 21 | -1.444 | -1.5896E-04 | -9.0688E-07 | -1.4501E-09 | -3.4217E-11 |
| 23 | -0.8485 | 1.2278E-04 | 1.9716E-07 | -6.5204E-09 | 4.3668E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 29.59 | mm | 0.118 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 107.09 | mm | 0.428 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
