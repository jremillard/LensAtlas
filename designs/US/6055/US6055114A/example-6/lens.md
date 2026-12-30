# Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9

- lens: US6055114A/example-6
- source: US6055114A
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.9
- half_field_deg: 38.2 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.9, with a half field of 38.2 to 6.17
degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.9 | 38.195 | 1.5 | 6.6289 | 46.3869 | 25.5054 | 37.9299 |
| 2 | 70 | 2.9 | 16.65 | 25.3244 | 11.5568 | 18.7471 | 9.1361 | 64.342996 |
| 3 | 140 | 2.9 | 8.5 | 47.6863 | 12.5568 | 7.9119 | 3.592 | 74.031281 |
| 4 | 194 | 2.9 | 6.165 | 55.7283 | 13.2952 | 1.75 | 1.1 | 75.955471 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.4739 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 79.7675 | 1 | air |  |
| 3 | 78.3732 | 10.8 | 1.603 / 65.42 | element 2 |
| 4 | -598.6823 | 0.1 | air |  |
| 5 | 75.4621 | 4.6 | 1.6516 / 58.44 | element 3 |
| 6 | 146.9455 | d6 | air |  |
| 7 | 224.7221 | 1.2 | 1.7945 / 45.4 | element 4, asphere |
| 8 | 31.6589 | 7.1 | air |  |
| 9 | -378.7238 | 0.9 | 1.835 / 42.97 | element 5 |
| 10 | 41.4993 | 5 | 1.84666 / 23.83 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | -47.6057 | 1 | 1.6485 / 53.03 | element 7 |
| 13 | 54.3989 | 3.45 | 1.84666 / 23.83 | element 8 |
| 14 | 290.6579 | d14 | air |  |
| 15 | infinity | 0.6 | air | stop |
| 16 | 70.4505 | 3.5 | 1.618 / 63.39 | element 9 |
| 17 | 907.3141 | 0.1 | air |  |
| 18 | 72.1525 | 7.8 | 1.49782 / 82.52 | element 10 |
| 19 | -50.1018 | 1 | 1.834 / 37.35 | element 11 |
| 20 | -294.3438 | d20 | air |  |
| 21 | 87.3203 | 3.6 | 1.7433 / 49.23 | element 12, asphere |
| 22 | -209.5988 | 9.4 | air |  |
| 23 | 97.4086 | 10.1 | 1.49782 / 82.52 | element 13 |
| 24 | -41.5653 | 0.1 | air |  |
| 25 | 277.9666 | 2.3 | 1.80518 / 25.46 | element 14 |
| 26 | 30.9389 | 7.25 | air |  |
| 27 | 72.6771 | 4.5 | 1.84666 / 23.83 | element 15 |
| 28 | -402.4976 | 4.2 | air |  |
| 29 | -45.3072 | 1 | 1.835 / 42.97 | element 16 |
| 30 | -73.7649 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 9.01 | 4.5067E-07 | -1.0441E-09 | 1.67211E-12 | -9.7339E-16 |
| 21 | 1.1883 | -4.55797E-06 | -2.0245E-09 | -4.4388E-13 | -3.99852E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.4385 | mm | 0.258 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.145 | mm | 0.297 | printed | lens table of Example 6 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 76.0749 | mm | 0.304 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the aperture stop is between the third and the fourth lens group and
  moves with the fourth.
