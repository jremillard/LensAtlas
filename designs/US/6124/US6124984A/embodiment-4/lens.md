# Zoom lens, 9 elements, 1 to 2.833 mm, f/2.31 to 3.6

- lens: US6124984A/embodiment-4
- source: US6124984A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.833
- f_number: 2.31 to 3.6
- half_field_deg: 31.81 to 11.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical zoom lens system".
It has 9 elements and one aspheric surface. The focal length is 1 to 2.833 mm at f/2.31 to 3.6, with
a half field of 31.81 to 11.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.315 | 31.81 | 2.91504 | 0.41638 | 0.370705 |
| 2 | 1.667 | 2.784 | 19.275 | 1.37073 | 1.26928 | 0.370685 |
| 3 | 2.833 | 3.596 | 11.235 | 0.41689 | 2.76185 | 0.370636 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.5971 | 0.1805 | 1.8061 / 33.27 | element 1 |
| 2 | 1.3848 | 0.3888 | air |  |
| 3 | -7.6324 | 0.1528 | 1.5168 / 64.2 | element 2 |
| 4 | 1.3383 | 0.4444 | 1.84666 / 23.78 | element 3 |
| 5 | 3.9968 | d5 | air |  |
| 6 | infinity | 0.1389 | air | stop |
| 7 | 4.9313 | 0.2777 | 1.835 / 42.97 | element 4 |
| 8 | -8.283 | 0.0208 | air |  |
| 9 | 1.4933 | 0.8193 | 1.67003 / 47.19 | element 5 |
| 10 | -2.1814 | 0.5277 | 1.84666 / 23.78 | element 6 |
| 11 | 1.1523 | 0.1875 | air |  |
| 12 | -8.3879 | 0.2638 | 1.6727 / 32.17 | element 7 |
| 13 | -3.5878 | 0.2222 | air |  |
| 14 | 1.8812 | 0.3472 | 1.702 / 40.18 | element 8 |
| 15 | 26.2269 | d15 | air |  |
| 16 | 10.0165 | 0.2638 | 1.66547 / 55.18 | element 9 |
| 17 | -5.4457 | 0.1389 | air | asphere |
| 18 | infinity | 0.5319 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 1 | 8.52229E-02 | -2.09E-02 | 4.81258E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.371 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 1.667 | mm | 0.00667 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.371 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 2.833 | mm | 0.0113 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.371 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
