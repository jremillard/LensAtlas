# Zoom lens, 7 elements, 28.9 to 93.3 mm, f/5.8 to 12.6

- lens: US6510009B2/embodiment-2
- source: US6510009B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 93.3
- f_number: 5.8 to 12.6
- half_field_deg: 38.2 to 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens and photographing
apparatus using the same". It has 7 elements and one aspheric surface. The focal length is 28.9 to
93.3 mm at f/5.8 to 12.6, with a half field of 38.2 to 13.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 28.9 | 5.8 | 38.2 | 12.10599 | 6.016684 |
| 2 | 67.9 | 8.5 | 17.9 | 3.28101 | 44.36852 |
| 3 | 93.3 | 12.6 | 13.2 | 1.5 | 69.358208 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.6701 | 2.9047 | 1.7859 / 44.2 | element 1 |
| 2 | 32.1819 | 0.2214 | air |  |
| 3 | 15.6248 | 5.0622 | 1.48749 / 70.23 | element 2 |
| 4 | 24.181 | 1.0149 | air |  |
| 5 | 37.3964 | 2.3 | 1.52542 / 55.78 | element 3, asphere |
| 6 | 57.677 | 0.4985 | air |  |
| 7 | 21.2083 | 5.1775 | 1.48749 / 70.23 | element 4 |
| 8 | -10.7043 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -187.182 | 3.869 | 1.53172 / 48.84 | element 5 |
| 11 | -16.6213 | 0.7 | air |  |
| 12 | -24.4813 | 1.3 | 1.744 / 44.78 | element 6 |
| 13 | 300 | 5.2716 | air |  |
| 14 | -11.7 | 1.8 | 1.744 / 44.78 | element 7 |
| 15 | -42.0068 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.9093E-04 | -1.3223E-06 | -6.5491E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.01639 | mm | 0.0241 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 67.9 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.3665 | mm | 0.177 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 93.3 | mm | 0.373 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.35419 | mm | 0.277 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
