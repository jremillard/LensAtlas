# Zoom lens, 7 elements, 29 to 112 mm, f/5.3 to 12

- lens: US6353507B1/embodiment-3
- source: US6353507B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 112
- f_number: 5.3 to 12
- half_field_deg: 36.4 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens systems". It has 7
elements and 3 aspheric surfaces. The focal length is 29 to 112 mm at f/5.3 to 12, with a half field
of 36.4 to 10.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 29 | 5.3 | 36.4 | 3.51 | 10.46 | 8.300301 |
| 2 | 50 | 7.2 | 24.1 | 5.25 | 3.59 | 31.376778 |
| 3 | 112 | 12 | 10.9 | 0.25 | 2.03 | 75.050446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.552 | 1.2 | 1.77 / 50.2 | element 1, asphere |
| 2 | -145.55 | 1.75 | 1.7214 / 28.5 | element 2 |
| 3 | -65.528 | d3 | air |  |
| 4 | 16.367 | 4.56 | 1.48749 / 70.2 | element 3 |
| 5 | -10.651 | 1.5 | 1.84499 / 34.6 | element 4 |
| 6 | -66.271 | 0.58 | air |  |
| 7 | 47.302 | 2.83 | 1.73077 / 40.5 | element 5 |
| 8 | -17.949 | 0.75 | air | asphere |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | -48.69 | 2.69 | 1.58547 / 29.9 | 9 in the patent, element 6, asphere |
| 11 | -21.317 | 4.65 | air | 10 in the patent |
| 12 | -9.968 | 1.4 | 1.80133 / 46 | 11 in the patent, element 7 |
| 13 | -88.559 | d13 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 7.095E-06 | 7.422E-08 | 0 |
| 8 | 0 | 6.396E-05 | -7.571E-08 | 9.337E-10 |
| 10 | 0 | 5.483E-05 | -3.621E-08 | 4.952E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.31 | mm | 0.0332 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.4 | mm | 0.126 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 112 | mm | 0.448 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.13 | mm | 0.301 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
