# Zoom lens, 9 elements, 8.27 to 23.6 mm, f/2.8 to 4.8

- lens: US6333823B1/embodiment-8
- source: US6333823B1
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.27 to 23.6
- f_number: 2.8 to 4.8
- half_field_deg: 30.3 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 8.27 to 23.6 mm at f/2.8 to 4.8, with a half
field of 30.3 to 11.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d11 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.27 | 2.8 | 30.3 | 1.8 | 12.243 | 9.553 | 7.055 | 0.00033 |
| 2 | 22.9 | 4.7 | 11.5 | 12.336 | 1.708 | 1.302 | 15.307 | -0.000134 |
| 3 | 23.6 | 4.8 | 11.2 | 12.319 | 1.724 | 0.827 | 15.782 | 0.000457 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.204 | 4.78 | 1.48749 / 70.2 | element 1 |
| 2 | 769.066 | d2 | air |  |
| 3 | 23.217 | 1.4 | 1.757 / 47.8 | element 2, asphere |
| 4 | 7.114 | 4.402 | air |  |
| 5 | 421.841 | 1.3 | 1.816 / 46.6 | element 3 |
| 6 | 23.859 | 0.1 | air |  |
| 7 | 10.505 | 3 | 1.84666 / 23.8 | element 4 |
| 8 | 15.674 | d8 | air |  |
| 9 | infinity | 10 | 1.51633 / 64.1 |  |
| 10 | infinity | 1 | air |  |
| 11 | infinity | d11 | air | stop in the patent, stop |
| 12 | 9.664 | 2.891 | 1.58913 / 61.2 | 11 in the patent, element 5, asphere |
| 13 | -29.254 | 0.172 | air | 12 in the patent |
| 14 | 22.388 | 3 | 1.48749 / 70.2 | 13 in the patent, element 6 |
| 15 | -13.085 | 1.2 | 1.84666 / 23.8 | 14 in the patent, element 7 |
| 16 | -37.177 | 1.805 | air | 15 in the patent |
| 17 | 145.32 | 1.3 | 1.801 / 35 | 16 in the patent, element 8 |
| 18 | 6.679 | 2.455 | air | 17 in the patent |
| 19 | 12.031 | 2.753 | 1.7552 / 27.5 | 18 in the patent, element 9 |
| 20 | 126.242 | d20 | air | 19 in the patent |
| 21 | infinity | 3.79 | 1.51633 / 64.1 | 20 in the patent |
| 22 | infinity | d22 | air | 21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.493E-06 | 1.967E-07 | 6.97E-11 |
| 12 | 0 | -1.5E-04 | -6.453E-07 | -5.36E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.27 | mm | 0.0331 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 22.9 | mm | 0.0916 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 23.6 | mm | 0.0944 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
