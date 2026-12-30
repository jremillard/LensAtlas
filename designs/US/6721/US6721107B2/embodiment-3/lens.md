# Zoom lens, 6 elements, 28.5 to 118 mm, f/5.6 to 12.8

- lens: US6721107B2/embodiment-3
- source: US6721107B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.5 to 118
- f_number: 5.6 to 12.8
- half_field_deg: 36.9 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 28.5 to 118 mm at f/5.6 to 12.8, with a half field of 36.9 to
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
| 1 | 28.5 | 5.6 | 36.9 | 2.94 | 11.79 | 7.96391 |
| 2 | 70 | 7.8 | 17.1 | 1.2 | 4.42 | 43.657545 |
| 3 | 105 | 11.1 | 11.6 | 0.5 | 2.81 | 72.336931 |
| 4 | 118 | 12.8 | 10.4 | 0.28 | 2.49 | 82.767568 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.1 | 2.87 | 1.713 / 53.9 | element 1 |
| 2 | -139.225 | d2 | air |  |
| 3 | 16.21 | 5.52 | 1.48749 / 70.2 | element 2 |
| 4 | -10.967 | 1.5 | 1.801 / 35 | element 3 |
| 5 | -66.652 | 0.2 | air |  |
| 6 | 46.835 | 2.8 | 1.7275 / 40.3 | element 4 |
| 7 | -18.187 | d7 | air | asphere |
| 8 | -72.215 | 2.69 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -24.636 | 4.29 | air | asphere |
| 10 | -10.816 | 1.4 | 1.804 / 46.6 | element 6 |
| 11 | -148.687 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 7.212E-05 | -7.034E-08 | 4.114E-11 |
| 8 | 0 | 6.73E-05 | 8.857E-07 | 2.78E-09 |
| 9 | 0 | 6.315E-06 | 1.2E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.98 | mm | 0.0319 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.71 | mm | 0.175 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.48 | mm | 0.29 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 118 | mm | 0.472 | printed | lens table of Embodiment 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 82.85 | mm | 0.331 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table prints five F-numbers for four focal lengths, 5.6, 7.8, 7.7, 11.1 and 12.8. The third
  was left out: the first embodiment has it for a second position at 70 mm, and 12.8 belongs to 118
  mm there.
