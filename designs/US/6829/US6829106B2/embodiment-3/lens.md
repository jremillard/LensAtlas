# Zoom lens, 9 elements, 28.5 to 170 mm, f/5.5 to 13.5

- lens: US6829106B2/embodiment-3
- source: US6829106B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.5 to 170
- f_number: 5.5 to 13.5
- half_field_deg: 35.9 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "High zoom-ratio zoom lens system". It has 9
elements and 4 aspheric surfaces. The focal length is 28.5 to 170 mm at f/5.5 to 13.5, with a half
field of 35.9 to 7.2 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 28.5 | 5.5 | 35.9 | 2.4 | 2.8 | 11.88 | 8.38 |
| 2 | 71.21 | 11.6 | 17.1 | 3.89 | 2.8 | 3.4 | 48.16413 |
| 3 | 110.81 | 9.6 | 10.8 | 17.26 | 0.2 | 3.69 | 50.036875 |
| 4 | 170 | 13.5 | 7.2 | 17.45 | 0.2 | 1.7 | 86.620338 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.699 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | -38.452 | 0.1 | air |  |
| 3 | 32.456 | 3 | 1.497 / 81.6 | element 2 |
| 4 | -61.269 | d4 | air |  |
| 5 | -13.527 | 0.8 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 12.377 | 0.21 | air |  |
| 7 | 13.83 | 2.26 | 1.80518 / 25.4 | element 4 |
| 8 | 84.388 | d8 | air |  |
| 9 | 12.136 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 8.529 | 3.26 | 1.48749 / 70.2 | element 6 |
| 11 | -34.534 | 0.2 | air | asphere |
| 12 | 26.013 | 2.29 | 1.48749 / 70.2 | element 7 |
| 13 | -21.466 | d13 | air |  |
| 14 | -87.88 | 2.86 | 1.58547 / 29.9 | element 8, asphere |
| 15 | -19.026 | 3.11 | air | asphere |
| 16 | -9.305 | 1.4 | 1.72916 / 54.7 | element 9 |
| 17 | 378.935 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 8.9824E-05 | 3.0461E-07 | -1.9363E-09 |
| 11 | 0 | 9.9853E-05 | 8.3508E-07 | -1.3106E-08 |
| 14 | 0 | -1.031E-05 | 2.1777E-06 | 5.6448E-09 |
| 15 | 0 | -7.742E-05 | 1.7573E-06 | 6.1317E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 71.21 | mm | 0.285 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 110.81 | mm | 0.443 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 170 | mm | 0.68 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.41 | mm | 0.05 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.33 | mm | 0.193 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.32 | mm | 0.201 | printed | lens table of Embodiment 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 87.16 | mm | 0.349 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Two numbers of the table lost a digit in print: the last value of the fourth space is printed as
  "7.45" with a dash in front, 17.45 is meant, as in the other examples; the last back focus is
  printed as 7.16, 87.16 is meant. With 17.45 the table gives 86.62 mm there.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 110.3), `bf_3`
  (calculated 50.04), `f_4` (calculated 169.04), `bf_4` (calculated 86.62). All positions are off in
  the same direction, so one number of the table may be misprinted. It was not found; the table
  stays as printed.
