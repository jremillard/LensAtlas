# Zoom lens, 7 elements, 29 to 112 mm, f/5.2 to 12

- lens: US6353507B1/embodiment-1
- source: US6353507B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 112
- f_number: 5.2 to 12
- half_field_deg: 36.3 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens systems". It has 7
elements and 2 aspheric surfaces. The focal length is 29 to 112 mm at f/5.2 to 12, with a half field
of 36.3 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 29 | 5.2 | 36.3 | 3.73 | 9.38 | 8.676623 |
| 2 | 50 | 6.9 | 23.1 | 2.57 | 5.03 | 26.13695 |
| 3 | 112 | 12 | 10.9 | 0.25 | 1.99 | 73.932869 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.254 | 1 | 1.78908 / 47.7 | element 1 |
| 2 | -113.479 | 0.17 | air |  |
| 3 | -132.557 | 1.75 | 1.71567 / 28.8 | element 2 |
| 4 | -56.804 | d4 | air |  |
| 5 | 15.941 | 4.35 | 1.48749 / 70.2 | element 3 |
| 6 | -10.198 | 1.5 | 1.84481 / 35.7 | element 4 |
| 7 | -90.808 | 0.9 | air |  |
| 8 | 55.452 | 2.83 | 1.73077 / 40.5 | element 5 |
| 9 | -15.737 | 0.75 | air | asphere |
| 10 | infinity | d10 | air | stop in the patent, stop |
| 11 | -53.027 | 2.69 | 1.58547 / 29.9 | 10 in the patent, element 6, asphere |
| 12 | -22.06 | 3.95 | air | 11 in the patent |
| 13 | -9.35 | 1.4 | 1.80353 / 45.8 | 12 in the patent, element 7 |
| 14 | -96.112 | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 6.827E-05 | -2.02E-07 | 4E-09 |
| 11 | 0 | 7.968E-05 | -1.527E-07 | 1.273E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.68 | mm | 0.0347 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.16 | mm | 0.105 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 112 | mm | 0.448 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.8 | mm | 0.295 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
