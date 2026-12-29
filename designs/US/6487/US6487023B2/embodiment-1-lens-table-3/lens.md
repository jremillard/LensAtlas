# Zoom lens, 13 elements, 29 to 101.29 mm, f/3.6 to 4.7

- lens: US6487023B2/embodiment-1-lens-table-3
- source: US6487023B2
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.29
- f_number: 3.6 to 4.7
- half_field_deg: 38 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system and a zoom lens
barrel therefor". It has 13 elements and one aspheric surface. The focal length is 29 to 101.29 mm
at f/3.6 to 4.7, with a half field of 38 to 11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 38 | 1.94 | 10.78 | 7.64 | 39.487977 |
| 2 | 50 | 4.2 | 22.9 | 13.38 | 5.84 | 4.36 | 52.274222 |
| 3 | 101.29 | 4.7 | 11.7 | 29.12 | 1.14 | 2.25 | 65.324406 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.202 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 69.824 | 6.91 | 1.60311 / 60.7 | element 2 |
| 3 | -238.042 | 0.1 | air |  |
| 4 | 37.783 | 4.81 | 1.6968 / 55.5 | element 3 |
| 5 | 69.749 | d5 | air |  |
| 6 | 74.32 | 1.5 | 1.83481 / 42.7 | element 4 |
| 7 | 13.351 | 5.04 | air |  |
| 8 | -26.04 | 1.3 | 1.804 / 46.6 | element 5 |
| 9 | 128.299 | 0.1 | air |  |
| 10 | 31.61 | 4.2 | 1.84666 / 23.8 | element 6 |
| 11 | -31.61 | 0.49 | air |  |
| 12 | -23.568 | 1.3 | 1.804 / 46.6 | element 7 |
| 13 | 886 | d13 | air |  |
| 14 | infinity | 1 | air | stop in the patent, stop |
| 15 | 32.4 | 3.94 | 1.6968 / 55.5 | 14 in the patent, element 8 |
| 16 | -42.907 | 0.1 | air | 15 in the patent |
| 17 | 27.56 | 3.9 | 1.48749 / 70.2 | 16 in the patent, element 9 |
| 18 | -82.03 | 1.07 | air | 17 in the patent |
| 19 | -26.589 | 1.5 | 1.84666 / 23.8 | 18 in the patent, element 10 |
| 20 | 4861.178 | d20 | air | 19 in the patent |
| 21 | 53.834 | 4.09 | 1.58913 / 61.2 | 20 in the patent, element 11 |
| 22 | -23.825 | 1.66 | air | 21 in the patent |
| 23 | -303.03 | 0.3 | 1.527 / 43.2 | 22 in the patent, element 12, asphere |
| 24 | -76.269 | 2 | 1.7725 / 49.6 | 23 in the patent, element 13 |
| 25 | 47.073 | d25 | air | 24 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 23 | -1 | -5.796E-05 | -9.589E-08 | -5.673E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.5 | mm | 0.158 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.3 | mm | 0.209 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 101.29 | mm | 0.405 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.42 | mm | 0.262 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
