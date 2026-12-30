# Zoom lens, 9 elements, 1 to 3.559 mm, f/2.14 to 4.09

- lens: US6304389B1/embodiment-3
- source: US6304389B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.559
- f_number: 2.14 to 4.09
- half_field_deg: 40.39 to 12.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 1 to 3.559 mm at f/2.14 to 4.09, with a half
field of 40.39 to 12.13 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.14 | 40.39 | 4.45305 | 0.55151 | 0.589111 |
| 2 | 2.034 | 2.92 | 21.11 | 1.60239 | 2.15459 | 0.589133 |
| 3 | 3.559 | 4.09 | 12.13 | 0.4206 | 4.51993 | 0.589171 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1958 | 0.2203 | 1.80411 / 46.54 | element 1, asphere |
| 2 | 1.7074 | 0.8474 | air |  |
| 3 | -9.4057 | 0.1864 | 1.80411 / 46.54 | element 2 |
| 4 | 2.9519 | 0.1695 | air |  |
| 5 | 3.1662 | 0.5423 | 1.84666 / 23.78 | element 3 |
| 6 | -29.2772 | d6 | air |  |
| 7 | infinity | 0.1695 | air | stop |
| 8 | 6.2712 | 0.5084 | 1.835 / 42.97 | element 4 |
| 9 | -9.6191 | 0.0339 | air |  |
| 10 | 1.9296 | 0.6779 | 1.67003 / 47.19 | element 5 |
| 11 | -4.1119 | 0.7627 | 1.84666 / 23.78 | element 6 |
| 12 | 1.5233 | 0.2542 | air |  |
| 13 | 6.7094 | 0.4237 | 1.6727 / 32.17 | element 7 |
| 14 | -8.8116 | 0.0339 | air |  |
| 15 | 5.2908 | 0.4237 | 1.713 / 53.93 | element 8 |
| 16 | 12.3765 | d16 | air |  |
| 17 | 6.7793 | 0.4237 | 1.66547 / 55.18 | element 9 |
| 18 | -5.7643 | 0.1695 | air | asphere |
| 19 | infinity | 0.5661 | 1.4585 / 67.85 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.07998E-02 | -1.44312E-03 | 1.80087E-04 |
| 18 | 0 | 3.85952E-02 | -2.1645E-02 | 9.4123E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.589 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 2.034 | mm | 0.00814 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.589 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 3.559 | mm | 0.0142 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.589 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
