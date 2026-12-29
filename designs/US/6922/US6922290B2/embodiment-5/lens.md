# Zoom lens, 7 elements, 39 to 142 mm, f/5.6 to 3.4

- lens: US6922290B2/embodiment-5
- source: US6922290B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 142
- f_number: 5.6 to 3.4
- half_field_deg: 28.4 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 7 elements and one
aspheric surface. The focal length is 39 to 142 mm at f/5.6 to 3.4, with a half field of 28.4 to 8.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39 | 5.6 | 28.4 | 15.53 | 8.467632 |
| 2 | 70 | 8 | 17.1 | 7.85 | 34.563953 |
| 3 | 142 | 3.4 | 8.7 | 2.95 | 95.160687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.371 | 2.3 | 1.50818 / 55.6 | element 1 |
| 2 | 87.812 | 1.39 | air |  |
| 3 | -17.448 | 3 | 1.8435 / 42 | element 2 |
| 4 | -134.677 | 1.84 | air |  |
| 5 | 217.962 | 2.8 | 1.48749 / 70.2 | element 3 |
| 6 | -17.451 | 1.09 | air |  |
| 7 | 53.01 | 3.26 | 1.50655 / 58.7 | element 4 |
| 8 | -11.064 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | -18.975 | d9 | air |  |
| 10 | -44.15 | 2.53 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -26.89 | 5.17 | air |  |
| 12 | -10.326 | 1.4 | 1.69 / 56.2 | element 7 |
| 13 | -49.389 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.8705E-05 | 2.1617E-07 | 3E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.47 | mm | 0.0339 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.58 | mm | 0.138 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 142 | mm | 0.568 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 95.22 | mm | 0.381 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-number: the patent prints 3.4 at the longest focal length. The other embodiments have 13.4
  there, so this is probably a misprint.
