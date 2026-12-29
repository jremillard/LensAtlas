# Zoom lens, 7 elements, 39 to 135 mm, f/5.3 to 12.5

- lens: US6421186B2/embodiment-3
- source: US6421186B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 135
- f_number: 5.3 to 12.5
- half_field_deg: 28.4 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 39 to 135 mm at f/5.3 to 12.5, with a half
field of 28.4 to 9.1 degrees. The table gives 3 positions.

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
| 1 | 39 | 5.3 | 28.4 | 3.22 | 13.01 | 8.71778 |
| 2 | 70 | 6.9 | 16.9 | 3 | 6.17 | 33.1854 |
| 3 | 135 | 12.5 | 9.1 | 2.72 | 2.04 | 84.052955 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.889 | 2.3 | 1.48089 / 69.6 | element 1 |
| 2 | 184.972 | 1.18 | air |  |
| 3 | -17.73 | 1.5 | 1.84666 / 41.7 | element 2, asphere |
| 4 | -70.882 | d4 | air | asphere |
| 5 | -197.826 | 2.62 | 1.4803 / 67.6 | element 3 |
| 6 | -15.553 | 0.7 | air |  |
| 7 | 111.299 | 3.26 | 1.50101 / 58.2 | element 4 |
| 8 | -10.429 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | -18.074 | 1 | air |  |
| 10 | infinity | d10 | air | stop in the patent, stop |
| 11 | -51.096 | 2.53 | 1.58547 / 29.9 | 10 in the patent, element 6, asphere |
| 12 | -26.692 | 4.41 | air | 11 in the patent |
| 13 | -10.34 | 1.4 | 1.69 / 56.2 | 12 in the patent, element 7 |
| 14 | -83.401 | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.451E-05 | -5.42E-07 | 0 |
| 4 | 0 | 2.998E-05 | -5.386E-07 | 0 |
| 11 | 0 | 7.348E-05 | 1.225E-07 | 3.939E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.72 | mm | 0.0349 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.19 | mm | 0.133 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.22 | mm | 0.337 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
