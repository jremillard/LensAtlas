# Zoom lens, 8 elements, 5.08 to 10.73 mm, f/2.4 to 3.7

- lens: US7443600B2/embodiment-5
- source: US7443600B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 10.73
- f_number: 2.4 to 3.7
- half_field_deg: 23.9 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 8 elements and 2 aspheric surfaces. The focal length is 5.08 to 10.73 mm at f/2.4
to 3.7, with a half field of 23.9 to 11.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d12 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.08 | 2.4 | 23.9 | 4.65 | 14.08 | 0.75 | 2.4 | 3.729909 |
| 2 | 8.07 | 3.1 | 15.6 | 9.09 | 5.68 | 1.02 | 6.09 | 3.730441 |
| 3 | 10.73 | 3.7 | 11.85 | 9.02 | 2.51 | 1.25 | 9.1 | 3.73443 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 1.2 | 1.48749 / 70.2 | element 1 |
| 2 | 12.02 | d2 | air |  |
| 3 | 24.047 | 1 | 1.6935 / 53.2 | element 2 |
| 4 | 5.215 | 2.37 | air | asphere |
| 5 | 6.834 | 1.6 | 1.84666 / 23.8 | element 3 |
| 6 | 8.551 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 5.473 | 2.5 | 1.6935 / 53.2 | element 4, asphere |
| 9 | 162.507 | 0.8 | 1.69895 / 30.1 | element 5 |
| 10 | 4.632 | 0.53 | air |  |
| 11 | 8.174 | 2.4 | 1.6968 / 55.5 | element 6 |
| 12 | -23.431 | d12 | air |  |
| 13 | 23.684 | 2 | 1.48749 / 70.2 | element 7 |
| 14 | -21.027 | 0.8 | 1.80518 / 25.4 | element 8 |
| 15 | -55.615 | 1.4 | air |  |
| 16 | infinity | 2 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.04314704 | -1.54363E-04 | -2.95368E-07 | -6.05464E-07 |
| 8 | 0.815864 | -1.04246E-03 | -3.91678E-06 | -4.8294E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 8.07 | mm | 0.0323 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 10.73 | mm | 0.0429 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 4: the patent prints k = -4.314704e-01. With e-02 the image is up to twenty times sharper
  at the edge of the field in all three positions, so the exponent is taken for a misprint.
