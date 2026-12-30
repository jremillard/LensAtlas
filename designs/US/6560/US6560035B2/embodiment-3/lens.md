# Zoom lens, 7 elements, 28.5 to 118 mm, f/5.6 to 12.8

- lens: US6560035B2/embodiment-3
- source: US6560035B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.5 to 118
- f_number: 5.6 to 12.8
- half_field_deg: 38 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 28.5 to 118 mm at f/5.6 to 12.8, with a half field of 38 to
10.4 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 28.5 | 5.6 | 38 | 3.05 | 11.42 | 8.133419 |
| 2 | 70 | 7.8 | 17.1 | 1 | 4.6 | 42.479008 |
| 3 | 105 | 11.2 | 11.6 | 0.6 | 2.81 | 71.748659 |
| 4 | 118 | 12.8 | 10.4 | 0.5 | 2.42 | 82.443563 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.625 | 1.2 | 1.7433 / 49.3 | element 1 |
| 2 | 85.254 | 1.93 | 1.66853 / 31.5 | element 2 |
| 3 | -85.254 | d3 | air |  |
| 4 | 16.113 | 4.89 | 1.48749 / 70.2 | element 3 |
| 5 | -10.202 | 1.5 | 1.845 / 33.4 | element 4 |
| 6 | -53.168 | 0.38 | air |  |
| 7 | 63.186 | 2.8 | 1.7275 / 40.3 | element 5 |
| 8 | -16.306 | d8 | air | asphere |
| 9 | -97.305 | 2.69 | 1.58547 / 29.9 | element 6, asphere |
| 10 | -26.87 | 4.52 | air |  |
| 11 | -9.889 | 1.4 | 1.79137 / 47.2 | element 7 |
| 12 | -96.573 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 7.1417E-05 | -2.4347E-07 | 3.3799E-09 |
| 9 | 0 | 7.2743E-05 | -2.7352E-07 | 1.0714E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.46 | mm | 0.17 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.7 | mm | 0.287 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 118 | mm | 0.472 | printed | lens table of Embodiment 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
