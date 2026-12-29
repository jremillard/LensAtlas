# Zoom lens, 7 elements, 23.5 to 67.5 mm, f/4.8 to 9.8

- lens: US6072638A/embodiment-1-lens-table-4
- source: US6072638A
- example: Embodiment 1 lens table 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.5 to 67.5
- f_number: 4.8 to 9.8
- half_field_deg: 35.6 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 23.5 to 67.5 mm at f/4.8 to 9.8, with a half
field of 35.6 to 14.3 degrees. The table gives 3 positions.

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
| 1 | 23.5 | 4.8 | 35.6 | 7.34 | 6.247659 |
| 2 | 35 | 5.4 | 25.9 | 4.28 | 16.153262 |
| 3 | 67.5 | 9.8 | 14.3 | 1.26 | 44.235314 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.651 | 1 | 1.835 / 42.8 | element 1 |
| 2 | 39.243 | 2.01 | 1.70281 / 29.8 | element 2 |
| 3 | -30.796 | 0.2 | air |  |
| 4 | 12.925 | 2.95 | 1.48749 / 70.2 | element 3 |
| 5 | -8.342 | 1 | 1.84499 / 31.5 | element 4 |
| 6 | -56.286 | 1.3 | air |  |
| 7 | 39.468 | 2.22 | 1.73077 / 40.5 | element 5 |
| 8 | -12.913 | 1 | air | asphere |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | -65.073 | 2.05 | 1.58547 / 29.9 | 9 in the patent, element 6, asphere |
| 11 | -26.339 | 3.81 | air | 10 in the patent |
| 12 | -7.143 | 1.15 | 1.8057 / 46.5 | 11 in the patent, element 7 |
| 13 | -37.17 | d13 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.469E-04 | -3.34E-07 | 1.196E-08 |
| 10 | 0 | 1.849E-04 | 4.746E-07 | 5.141E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.5 | mm | 0.094 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.26 | mm | 0.025 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.2 | mm | 0.0648 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_3 | focal length | position 3 | 67.5 | mm | 0.27 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.28 | mm | 0.177 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
