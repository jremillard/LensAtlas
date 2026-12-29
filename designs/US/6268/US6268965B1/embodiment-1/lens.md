# Zoom lens, 6 elements, 23.5 to 67.5 mm, f/4.8 to 9.8

- lens: US6268965B1/embodiment-1
- source: US6268965B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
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

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 6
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 23.5 | 4.8 | 35.6 | 7.66 | 6.238982 |
| 2 | 35 | 5.3 | 26 | 4.56 | 16.305464 |
| 3 | 67.5 | 9.8 | 14.3 | 1.51 | 44.78108 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.664 | 2.26 | 1.8221 / 45.6 | element 1 |
| 2 | -38.481 | 0.47 | air |  |
| 3 | 13.283 | 3.71 | 1.48749 / 70.2 | element 2 |
| 4 | -8.282 | 1 | 1.84177 / 36.1 | element 3 |
| 5 | -43.202 | 0.2 | air |  |
| 6 | 38.821 | 2.54 | 1.73077 / 40.5 | element 4 |
| 7 | -12.273 | 0.8 | air | asphere |
| 8 | infinity | d8 | air | stop in the patent, stop |
| 9 | -53.302 | 2.41 | 1.58547 / 29.9 | 8 in the patent, element 5, asphere |
| 10 | -23.07 | 3.42 | air | 9 in the patent |
| 11 | -7.334 | 1.2 | 1.835 / 44.8 | 10 in the patent, element 6 |
| 12 | -36.789 | d12 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 1.834E-04 | -8.021E-07 | 2.25E-08 |
| 9 | 0 | 1.978E-04 | -6.365E-07 | 7.02E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.5 | mm | 0.094 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.24 | mm | 0.025 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.3 | mm | 0.0652 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 67.5 | mm | 0.27 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.72 | mm | 0.179 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
