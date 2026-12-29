# Zoom lens, 7 elements, 39 to 116 mm, f/4.9 to 11.5

- lens: US6236518B1/embodiment-2
- source: US6236518B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 116
- f_number: 4.9 to 11.5
- half_field_deg: 28.5 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and one aspheric surface. The focal length is 39 to 116 mm at f/4.9 to 11.5, with a half
field of 28.5 to 10.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 39 | 4.9 | 28.5 | 11.63 | 9.341659 |
| 2 | 60 | 6.1 | 19.5 | 6.55 | 25.836945 |
| 3 | 116 | 11.5 | 10.5 | 2 | 69.787084 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.61 | 2.3 | 1.48 / 68.1 | element 1 |
| 2 | -187.763 | 0.9 | air |  |
| 3 | -16.948 | 1.5 | 1.847 / 38.7 | element 2 |
| 4 | -71.756 | 3.5 | air |  |
| 5 | -234.02 | 2.49 | 1.48 / 67.2 | element 3 |
| 6 | -15.444 | 0.45 | air |  |
| 7 | 83.516 | 3.23 | 1.51481 / 53.4 | element 4 |
| 8 | -10.724 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | -19.638 | 1 | air |  |
| 10 | infinity | d10 | air | stop in the patent, stop |
| 11 | -99.168 | 2.53 | 1.58547 / 29.9 | 10 in the patent, element 6, asphere |
| 12 | -36.994 | 4.85 | air | 11 in the patent |
| 13 | -10.106 | 1.4 | 1.74416 / 51.5 | 12 in the patent, element 7 |
| 14 | -56.878 | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 7.331E-05 | 2.608E-07 | 3.627E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.34 | mm | 0.0374 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.81 | mm | 0.103 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 116 | mm | 0.464 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.76 | mm | 0.279 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
