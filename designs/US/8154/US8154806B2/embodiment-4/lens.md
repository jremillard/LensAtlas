# Zoom lens, 11 elements, 6.2 to 52.05 mm, f/2.86 to 5.92

- lens: US8154806B2/embodiment-4
- source: US8154806B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 52.05
- f_number: 2.86 to 5.92
- half_field_deg: 29.93 to 3.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 11 elements and 5 aspheric surfaces. The focal length is 6.2 to 52.05 mm at f/2.86 to
5.92, with a half field of 29.93 to 3.92 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.2 | 2.86 | 29.935 | 0.7 | 3.07 | 18.38 | 5.41 | 5.55 | 0.152799 |
| 2 | 11.97 | 4.24 | 16.605 | 1.33 | 3.28 | 8.83 | 16.37 | 3.93 | 0.151211 |
| 3 | 52.05 | 5.92 | 3.925 | 19.76 | 0.93 | 1.11 | 26.99 | 3.39 | 0.135729 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.249 | 0.1 | 1.62524 / 25.2 | element 1, asphere |
| 2 | 19.56 | 3.71 | 1.8352 / 53 | element 2 |
| 3 | 131.938 | 0.1 | 1.59696 / 29.4 | element 3 |
| 4 | 62.39 | d4 | air | asphere |
| 5 | 47.005 | 0.95 | 1.816 / 46.6 | element 4 |
| 6 | 8.658 | 4 | air |  |
| 7 | infinity | 11.5 | 2.0033 / 28.3 |  |
| 8 | infinity | d8 | air |  |
| 9 | -25.03 | 1.35 | 1.56732 / 42.8 | element 5, asphere |
| 10 | 12.972 | 0.41 | air |  |
| 11 | 16.074 | 1.48 | 1.92286 / 18.9 | element 6 |
| 12 | 60.477 | d12 | air |  |
| 13 | infinity | 0.65 | air | stop |
| 14 | 10.88 | 2.09 | 1.48749 / 70.2 | element 7, asphere |
| 15 | -28.952 | 0.1 | air |  |
| 16 | 6.168 | 3.17 | 1.48749 / 70.2 | element 8 |
| 17 | 11.459 | 0.6 | 2.0033 / 28.3 | element 9 |
| 18 | 5.134 | 2.35 | air |  |
| 19 | 10.468 | 1.26 | 1.48749 / 70.2 | element 10 |
| 20 | 51.682 | d20 | air |  |
| 21 | 31.729 | 2.08 | 1.48749 / 70.2 | element 11, asphere |
| 22 | -22.791 | d22 | air |  |
| 23 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.9 | air |  |
| 25 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.52213 | -6.9605E-07 | 3.4969E-08 | 1.55607E-10 | -4.90068E-13 |
| 4 | 10.9115 | 9.6839E-06 | 2.42334E-08 | 8.44382E-10 | -4.16289E-12 |
| 9 | -7.43571 | 4.79997E-05 | 1.60149E-06 | -4.58529E-08 | 9.26837E-10 |
| 14 | 1.55204 | -3.12111E-04 | -1.39192E-06 | -1.51094E-07 | 3.1405E-09 |
| 21 | 1.86927 | -1.6021E-04 | 1.19015E-05 | -5.29046E-07 | 1.00131E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.97 | mm | 0.0479 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 52.05 | mm | 0.208 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
