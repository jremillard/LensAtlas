# Zoom lens, 7 elements, 22.5 to 64 mm, f/4.8 to 9.8

- lens: US6072638A/embodiment-1-lens-table-3
- source: US6072638A
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 64
- f_number: 4.8 to 9.8
- half_field_deg: 36.8 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 22.5 to 64 mm at f/4.8 to 9.8, with a half
field of 36.8 to 15.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 22.5 | 4.8 | 36.8 | 7.51 | 6.238547 |
| 2 | 35 | 5.6 | 26.1 | 4.08 | 17.508506 |
| 3 | 64 | 9.8 | 15.1 | 1.29 | 43.57365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.416 | 1 | 1.83481 / 42.7 | element 1 |
| 2 | 12.959 | 2.58 | 1.70484 / 32.7 | element 2 |
| 3 | -31.559 | 0.2 | air |  |
| 4 | 12.09 | 3.01 | 1.48749 / 70.2 | element 3 |
| 5 | -8.244 | 1 | 1.845 / 30 | element 4 |
| 6 | -52.132 | 1.02 | air |  |
| 7 | 38.211 | 2.23 | 1.73077 / 40.5 | element 5 |
| 8 | -12.65 | 1 | air | asphere |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | -67.295 | 2.13 | 1.58547 / 29.9 | 9 in the patent, element 6, asphere |
| 11 | -23.254 | 3.63 | air | 10 in the patent |
| 12 | -7.143 | 1.1 | 1.79577 / 47.1 | 11 in the patent, element 7 |
| 13 | -45.934 | d13 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.56E-04 | -2.318E-07 | 1.198E-08 |
| 10 | 0 | 1.758E-04 | 4.913E-07 | 5.024E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.23 | mm | 0.0249 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.48 | mm | 0.0699 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.57 | mm | 0.174 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
