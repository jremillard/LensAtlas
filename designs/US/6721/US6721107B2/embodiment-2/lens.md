# Zoom lens, 6 elements, 28.5 to 118 mm, f/5.6 to 12.8

- lens: US6721107B2/embodiment-2
- source: US6721107B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.5 to 118
- f_number: 5.6 to 12.8
- half_field_deg: 37.2 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 28.5 to 118 mm at f/5.6 to 12.8, with a half field of 37.2 to
10.4 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 28.5 | 5.6 | 37.2 | 2.95 | 11.23 | 7.998718 |
| 2 | 70 | 7.8 | 17 | 1 | 4.43 | 42.017683 |
| 3 | 105 | 11.2 | 11.6 | 0.45 | 2.78 | 70.269132 |
| 4 | 118 | 12.8 | 10.4 | 0.3 | 2.43 | 80.528708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.672 | 2.83 | 1.72916 / 54.7 | element 1 |
| 2 | -89.839 | d2 | air |  |
| 3 | 16.827 | 5.15 | 1.48749 / 70.2 | element 2 |
| 4 | -10.212 | 1.5 | 1.801 / 35 | element 3 |
| 5 | -59.298 | 0.2 | air |  |
| 6 | 55.254 | 3.1 | 1.7275 / 40.3 | element 4 |
| 7 | -16.853 | d7 | air | asphere |
| 8 | -85.56 | 2.56 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -26.514 | 4.7 | air |  |
| 10 | -10.468 | 1.4 | 1.804 / 46.6 | element 6 |
| 11 | -158.616 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 7E-05 | -2.297E-07 | 2.526E-09 |
| 8 | 0 | 6.217E-05 | -3.459E-07 | 8.542E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42 | mm | 0.168 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.26 | mm | 0.281 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 118 | mm | 0.472 | printed | lens table of Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 80.62 | mm | 0.322 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table prints five F-numbers for four focal lengths, 5.6, 7.8, 7.7, 11.2 and 12.8. The third
  was left out: the first embodiment has it for a second position at 70 mm, and 12.8 belongs to 118
  mm there.
