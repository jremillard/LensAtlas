# Zoom lens, 6 elements, 22.5 to 60 mm, f/5.8 to 9.8

- lens: US6268965B1/embodiment-2
- source: US6268965B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 60
- f_number: 5.8 to 9.8
- half_field_deg: 36.9 to 16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 6
elements and 2 aspheric surfaces. The focal length is 22.5 to 60 mm at f/5.8 to 9.8, with a half
field of 36.9 to 16 degrees. The table gives 3 positions.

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
| 1 | 22.5 | 5.8 | 36.9 | 7.1 | 6.213795 |
| 2 | 45 | 7.6 | 20.8 | 2.58 | 26.155285 |
| 3 | 60 | 9.8 | 16 | 1.45 | 39.463186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.458 | 1.2 | 1.71539 / 51.5 | element 1 |
| 2 | -27.172 | 0.3 | air |  |
| 3 | 13.975 | 3.03 | 1.48749 / 70.2 | element 2 |
| 4 | -7.205 | 1 | 1.845 / 33.7 | element 3 |
| 5 | -28.187 | 0.43 | air |  |
| 6 | 67.47 | 2.18 | 1.73077 / 40.5 | element 4 |
| 7 | -10.546 | 0.8 | air | asphere |
| 8 | infinity | d8 | air | stop in the patent, stop |
| 9 | -73.535 | 2.09 | 1.58547 / 29.9 | 8 in the patent, element 5, asphere |
| 10 | -23.955 | 2.96 | air | 9 in the patent |
| 11 | -7.143 | 1.2 | 1.8 / 46.8 | 10 in the patent, element 6 |
| 12 | -50.008 | d12 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 1.95E-04 | -8.276E-07 | 3.658E-08 |
| 9 | 0 | 2.175E-04 | -2.786E-07 | 7.491E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.22 | mm | 0.0249 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.14 | mm | 0.105 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.42 | mm | 0.158 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
