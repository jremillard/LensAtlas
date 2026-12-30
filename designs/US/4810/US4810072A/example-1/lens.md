# Zoom lens, 11 elements, 29 to 67.8 mm, f/3.6 to 4.6

- lens: US4810072A/example-1
- source: US4810072A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 67.8
- f_number: 3.6 to 4.6
- half_field_deg: 36.7 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and one
aspheric surface. The focal length is 29 to 67.8 mm at f/3.6 to 4.6, with a half field of 36.7 to
17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d19 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.7 | 28.532 | 0.104 | 1.54 | 35.127236 |
| 2 | 48.4 | not given | not given | 9.264 | 5.859 | 9.54 | 35.106963 |
| 3 | 67.8 | 4.6 | 17.7 | 1.022 | 11.614 | 17.54 | 35.084602 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.1 | 5 | 1.60311 / 60.7 | element 1 |
| 2 | -464.79 | 0.12 | air |  |
| 3 | 1373.26 | 1.75 | 1.804 / 46.6 | element 2 |
| 4 | 19.05 | 5.5 | air |  |
| 5 | -3259.04 | 1.36 | 1.804 / 46.6 | element 3 |
| 6 | 52.83 | 2.36 | air |  |
| 7 | 30.66 | 2.73 | 1.80518 / 25.4 | element 4 |
| 8 | 92.38 | d8 | air |  |
| 9 | 28.25 | 2.9 | 1.6968 / 55.5 | element 5 |
| 10 | 235.1 | 1.5 | air |  |
| 11 | infinity | 0.45 | air | stop |
| 12 | 25.19 | 2.8 | 1.6968 / 55.5 | element 6 |
| 13 | 113.27 | 0.12 | air |  |
| 14 | 22.26 | 2.7 | 1.60311 / 60.7 | element 7 |
| 15 | 36.19 | 1.56 | air |  |
| 16 | -105.64 | 2.69 | 1.84666 / 23.9 | element 8 |
| 17 | 15.7 | 2.08 | air |  |
| 18 | 116.71 | 2.49 | 1.71736 / 29.5 | element 9 |
| 19 | -30.33 | d19 | air | asphere |
| 20 | infinity | d20 | air |  |
| 21 | -66.953 | 1.2 | 1.804 / 46.6 | element 10 |
| 22 | 97.621 | 4 | 1.54072 / 47.2 | element 11 |
| 23 | -39.134 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 19 | 0 | -1.25144E-06 | -1.97423E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 48.4 | mm | 0.194 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 67.8 | mm | 0.271 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the aspheric surface in text.md has the powers 2, 4 and 6 of the height for B, C
  and D. The picture is sharp only when B belongs to the power 4 and C to the power 6, as usual, so
  this is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
