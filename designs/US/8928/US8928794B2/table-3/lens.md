# Zoom lens, 8 elements, 2.5 to 7.42 mm, f/1.33 to 1.89

- lens: US8928794B2/table-3
- source: US8928794B2
- example: TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.5 to 7.42
- f_number: 1.33 to 1.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 8 elements and 1 aspheric surface. The focal length is 2.5 to 7.42 mm at
f/1.33 to 1.89. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d7 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.5 | 1.33 | 26.1 | 7.84 | 0.76 | 2.77 | 1.26799 |
| 2 | 4.51 | 1.47 | 9.09 | 5.35 | 0.97 | 5.06 | 1.25742 |
| 3 | 7.42 | 1.89 | 3.28 | 1.7 | 1.41 | 8.27 | 1.26483 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.105 | 1.4 | 1.88300 / 40.8 | element 1 |
| 2 | 9.304 | 8.25 | air |  |
| 3 | -33.876 | 0.87 | 1.69680 / 55.5 | element 2 |
| 4 | 17.481 | 1.02 | air |  |
| 5 | 18.552 | 2.19 | 1.95906 / 17.5 | element 3 |
| 6 | 45.536 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 21.416 | 2.4 | 1.69350 / 53.2 | element 4, asphere |
| 9 | 103.258 | 0.4 | air |  |
| 10 | 15.438 | 3.8 | 1.59282 / 68.6 | element 5 |
| 11 | -21.319 | d11 | air |  |
| 12 | 17.344 | 2.78 | 1.88300 / 40.8 | element 6 |
| 13 | -15.471 | 0.7 | 1.76182 / 26.5 | element 7 |
| 14 | 6.519 | 2.78 | air |  |
| 15 | 11.304 | 2.2 | 1.59282 / 68.6 | element 8 |
| 16 | -44.287 | d16 | air |  |
| 17 | infinity | 2 | 1.52000 / 61.4 | prism, filter or cover glass |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -1.98534 | -1.44234E-04 | -2.9776E-07 | -9.3598E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.5 | mm | 0.01 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 4.51 | mm | 0.018 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 7.42 | mm | 0.0297 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
