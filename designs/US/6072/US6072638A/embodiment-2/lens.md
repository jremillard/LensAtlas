# Zoom lens, 7 elements, 21.5 to 61 mm, f/4.8 to 9.8

- lens: US6072638A/embodiment-2
- source: US6072638A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.5 to 61
- f_number: 4.8 to 9.8
- half_field_deg: 38.7 to 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 21.5 to 61 mm at f/4.8 to 9.8, with a half
field of 38.7 to 15.9 degrees. The table gives 3 positions.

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
| 1 | 21.5 | 4.8 | 38.7 | 7.57 | 6.222478 |
| 2 | 35 | 5.9 | 26.3 | 4.12 | 18.581764 |
| 3 | 61 | 9.8 | 15.9 | 1.77 | 42.451632 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.374 | 1 | 1.83481 / 42.7 | element 1 |
| 2 | 8.292 | 3.03 | 1.69657 / 33.3 | element 2 |
| 3 | -31.803 | 0.35 | air |  |
| 4 | 11.971 | 3.02 | 1.48749 / 70.2 | element 3 |
| 5 | -8.189 | 1.16 | 1.84499 / 28.4 | element 4 |
| 6 | -49.698 | 1.14 | air |  |
| 7 | 36.776 | 2.26 | 1.73077 / 40.5 | element 5 |
| 8 | -12.326 | 0.65 | air | asphere |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | -63.046 | 2.1 | 1.58547 / 29.9 | 9 in the patent, element 6, asphere |
| 11 | -23.439 | 3.5 | air | 10 in the patent |
| 12 | -7.143 | 1.2 | 1.78823 / 47.6 | 11 in the patent, element 7 |
| 13 | -55.882 | d13 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.509E-04 | -8.483E-07 | 2.893E-08 |
| 10 | 0 | 1.896E-04 | -9.211E-07 | 7.529E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.5 | mm | 0.086 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.22 | mm | 0.0249 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.62 | mm | 0.0745 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 61 | mm | 0.244 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.49 | mm | 0.17 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
