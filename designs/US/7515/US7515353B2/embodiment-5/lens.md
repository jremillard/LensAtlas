# Zoom lens, 11 elements, 4.84 to 46.54 mm, f/1.85 to 2.37

- lens: US7515353B2/embodiment-5
- source: US7515353B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.84 to 46.54
- f_number: 1.85 to 2.37
- half_field_deg: 30 to 3.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including zoom
lens system". It has 11 elements and one aspheric surface. The focal length is 4.84 to 46.54 mm at
f/1.85 to 2.37, with a half field of 30 to 3.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.84 | 1.85 | 30 | 0.6 | 17.66 | 4.33 | 4.85 | 2.065088 |
| 2 | 11.48 | 2.01 | 12.95 | 9.1 | 9.16 | 2.2 | 6.98 | 2.064825 |
| 3 | 46.54 | 2.37 | 3.25 | 17.6 | 0.66 | 5.77 | 3.41 | 2.080031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.8 | 1.05 | 1.84666 / 23.9 | element 1 |
| 2 | 20.883 | 4.1 | 1.60311 / 60.6 | element 2 |
| 3 | -1056.466 | 0.18 | air |  |
| 4 | 19.89 | 2.65 | 1.7725 / 49.6 | element 3 |
| 5 | 61.879 | d5 | air |  |
| 6 | 41.696 | 0.6 | 2 / 40 | element 4 |
| 7 | 6 | 2 | air |  |
| 8 | -18.236 | 0.65 | 1.62299 / 58.2 | element 5 |
| 9 | 16.608 | 1.2 | air |  |
| 10 | 13.462 | 1.3 | 1.92286 / 18.9 | element 6 |
| 11 | 50.962 | d11 | air |  |
| 12 | 9.206 | 2.25 | 1.6935 / 53.2 | element 7, asphere |
| 13 | -10264.8 | 1.26 | air |  |
| 14 | infinity | 2.2 | air | stop |
| 15 | 26.089 | 0.65 | 1.84666 / 23.9 | element 8 |
| 16 | 8.202 | 0.6 | air |  |
| 17 | 29.565 | 1.25 | 1.6968 / 55.5 | element 9 |
| 18 | -39.192 | d18 | air |  |
| 19 | 11.878 | 2.6 | 1.72 / 50.2 | element 10 |
| 20 | -10.473 | 0.55 | 1.84666 / 23.9 | element 11 |
| 21 | -42.769 | d21 | air |  |
| 22 | infinity | 2.4 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.23141 | -1.87458E-04 | -1.24981E-06 | -1.18548E-08 | -2.91408E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.84 | mm | 0.0194 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 11.48 | mm | 0.0459 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 46.54 | mm | 0.186 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
