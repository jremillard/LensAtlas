# Zoom lens, 12 elements, 5.045 to 58.729 mm, f/2.85 to 3.7

- lens: US7593165B2/example-3
- source: US7593165B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.045 to 58.729
- f_number: 2.85 to 3.7
- half_field_deg: 38.7 to 3.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image sensing apparatus". It
has 12 elements and 4 aspheric surfaces. The focal length is 5.045 to 58.729 mm at f/2.85 to 3.7,
with a half field of 38.7 to 3.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.045 | 2.85 | 38.699 | 0.5 | 24.1396 | 2.0285 | 3.2122 | 1.197723 |
| 2 | 17.457 | 3.652 | 12.202 | 14.761 | 8.6351 | 4.111 | 5.7721 | 1.196375 |
| 3 | 58.729 | 3.702 | 3.728 | 27.2426 | 0.7477 | 3.4779 | 6.8279 | 1.196317 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.772 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 28.374 | 4.8 | 1.48749 / 70.45 | element 2 |
| 3 | 496.259 | 0.1 | air |  |
| 4 | 27.555 | 3.4 | 1.7725 / 49.65 | element 3 |
| 5 | 81.579 | d5 | air |  |
| 6 | 62.848 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 9.355 | 4.4 | air |  |
| 8 | -28.218 | 0.7 | 1.713 / 53.93 | element 5 |
| 9 | 11.703 | 1.41 | air |  |
| 10 | 14.121 | 2.3 | 1.92286 / 20.88 | element 6 |
| 11 | 48.011 | d11 | air |  |
| 12 | 35.615 | 1.4 | 1.8042 / 46.49 | element 7 |
| 13 | -36.208 | 0.28 | air |  |
| 14 | infinity | 0.87 | air | stop |
| 15 | 10.535 | 2.6 | 1.59551 / 39.23 | element 8 |
| 16 | -8.462 | 2.8 | 1.8061 / 33.27 | element 9 |
| 17 | 5.535 | 2.7 | 1.65844 / 50.84 | element 10 |
| 18 | -11.674 | d18 | air |  |
| 19 | 7.1 | 1.1 | 1.607 / 27.1 | element 11, asphere |
| 20 | 3.401 | d20 | air | asphere |
| 21 | 22.815 | 3.4 | 1.53048 / 55.72 | element 12, asphere |
| 22 | -11.634 | 2.744 | air | asphere |
| 23 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -4.435E-03 | 3.6218E-04 | -3.5765E-05 | 1.7826E-06 |
| 20 | 0 | -7.2133E-03 | 3.896E-04 | -5.4771E-05 | 1.1718E-06 |
| 21 | 0 | 8.4309E-04 | 4.7699E-05 | -1.6842E-06 | 3.4713E-08 |
| 22 | 0 | 7.973E-04 | 3.781E-05 | -8.2557E-07 | 3.7474E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.045 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.699 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 17.457 | mm | 0.0698 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 58.729 | mm | 0.235 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
