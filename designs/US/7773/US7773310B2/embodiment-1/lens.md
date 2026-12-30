# Zoom lens, 11 elements, 4.814 to 26.89 mm, f/2.55 to 3.32

- lens: US7773310B2/embodiment-1
- source: US7773310B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.814 to 26.89
- f_number: 2.55 to 3.32
- half_field_deg: 32.99 to 6.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 11
elements and 5 aspheric surfaces. The focal length is 4.814 to 26.89 mm at f/2.55 to 3.32, with a
half field of 32.99 to 6.03 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.814 | 2.548 | 32.992 | 0.6 | 11.393 | 5.311 | 1.391 |
| 2 | 11.384 | 2.62 | 14.271 | 6.677 | 5.317 | 2.949 | 3.753 |
| 3 | 26.89 | 3.318 | 6.029 | 11.093 | 0.9 | 2.401 | 4.301 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.7 | 1.92286 / 20.88 | element 1 |
| 2 | 23.127 | 1.9136 | 1.5168 / 64.2 | element 2 |
| 3 | 60 | 1.1594 | air |  |
| 4 | infinity | 7.52 | 1.834 / 37.34 |  |
| 5 | infinity | 7.52 | 1.834 / 37.34 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 14.068 | 3.0647 | 1.62263 / 58.16 | element 3, asphere |
| 8 | -28.786 | d8 | air | asphere |
| 9 | 300.3 | 0.45 | 1.883 / 40.8 | element 4 |
| 10 | 6.921 | 1.3297 | air |  |
| 11 | -7.223 | 0.45 | 1.83481 / 42.72 | element 5 |
| 12 | 8.092 | 1.4665 | 1.92286 / 20.88 | element 6 |
| 13 | -31.146 | d13 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 9.701 | 1.75 | 1.62263 / 58.16 | element 7, asphere |
| 16 | -28.15 | d16 | air | asphere |
| 17 | 38.584 | 2.3178 | 1.80139 / 45.45 | element 8, asphere |
| 18 | -8.001 | 0.5 | 1.92286 / 20.88 | element 9 |
| 19 | -16.12 | d19 | air |  |
| 20 | 100.605 | 0.5 | 1.90366 / 31.32 | element 10 |
| 21 | 5.128 | 2.3675 | 1.48749 / 70.44 | element 11 |
| 22 | -15.903 | 5.0636 | air |  |
| 23 | infinity | 1.12 | 1.55232 / 63.4 |  |
| 24 | infinity | 0.43 | 1.56384 / 60.83 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | -3.94168E-05 |
| 8 | 0 | 4.65627E-05 |
| 15 | 0 | -1.96708E-04 |
| 16 | 0 | 9.70637E-05 |
| 17 | 0 | -2.00703E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.814 | mm | 0.0193 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.384 | mm | 0.0455 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 26.89 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 8, A4. The table gives -4.65627E-05, and this file uses 4.65627E-05
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 12 times smaller, and over the field about 97 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- The focus on the axis is not sharp at position 3 with the printed numbers and F-number. It gets
  sharp with A4 of surface 8 with the opposite sign, so that term may be misprinted. The table has
  it as printed.
