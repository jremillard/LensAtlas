# Zoom lens, 15 elements, 1 to 28.135 mm, f/2.87 to 4.56

- lens: US7848028B2/embodiment-1
- source: US7848028B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 28.135
- f_number: 2.87 to 4.56
- half_field_deg: 38.36 to 1.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system". It has 15
elements and 3 aspheric surfaces. The focal length is 1 to 28.135 mm at f/2.87 to 4.56, with a half
field of 38.36 to 1.51 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d20 | d23 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.87 | 38.36 | 0.145 | 10.439 | 0.291 | 3.091 | 0.349 | 1.404 | 0.133438 |
| 2 | 3.645 | 3.31 | 11.445 | 5.116 | 3.854 | 1.739 | 1.643 | 0.838 | 2.181 | 0.135084 |
| 3 | 12.489 | 3.67 | 3.47 | 8.744 | 0.913 | 2.826 | 0.556 | 1.51 | 3.411 | 0.134696 |
| 4 | 28.135 | 4.56 | 1.515 | 10.136 | 0.387 | 3.188 | 0.194 | 3.41 | 1.479 | 0.134633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.12502 | 0.271 | 1.90366 / 31.1 | element 1 |
| 2 | 9.48608 | 0.951 | 1.497 / 81.6 | element 2 |
| 3 | -51.73261 | 0.039 | air |  |
| 4 | 8.48093 | 0.684 | 1.603 / 65.5 | element 3 |
| 5 | 32.60152 | d5 | air |  |
| 6 | 11.5479 | 0.136 | 1.883 / 40.8 | element 4 |
| 7 | 1.86177 | 1.024 | air |  |
| 8 | -6.52876 | 0.116 | 1.816 / 46.6 | element 5 |
| 9 | 8.27779 | 0.019 | air |  |
| 10 | 3.64989 | 0.565 | 1.92286 / 20.8 | element 6 |
| 11 | -160.52842 | 0.116 | 1.804 / 46.6 | element 7 |
| 12 | 8.33424 | d12 | air |  |
| 13 | infinity | 0.31 | air | stop |
| 14 | 2.53827 | 1.129 | 1.618 / 63.4 | element 8, asphere |
| 15 | -3.52574 | 0.116 | 1.60342 / 38 | element 9 |
| 16 | 2.55929 | 0.131 | air |  |
| 17 | 5.63272 | 0.291 | 1.804 / 46.6 | element 10 |
| 18 | -6.91459 | d18 | air |  |
| 19 | 17.88623 | 0.116 | 1.603 / 65.5 | element 11 |
| 20 | 4.0766 | d20 | air | asphere |
| 21 | 3.87454 | 0.423 | 1.603 / 65.5 | element 12 |
| 22 | -2.76958 | 0.097 | 1.70154 / 41.2 | element 13 |
| 23 | 4.21801 | d23 | air |  |
| 24 | 3.46585 | 0.387 | 1.603 / 65.5 | element 14, asphere |
| 25 | -6.75613 | 0.107 | 1.92286 / 20.8 | element 15 |
| 26 | -8.05212 | d26 | air |  |
| 27 | infinity | 0.277 | 1.5168 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 1.247762 | -1.61161E-02 | -3.22767E-03 | -1.19053E-04 | -4.37029E-04 |
| 20 | 0 | 1.12379E-03 | -1.3195E-03 | 2.33181E-04 | 0 |
| 24 | -0.481032 | -3.38238E-03 | 5.30431E-03 | -5.06693E-03 | 1.65546E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.134 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 3.645 | mm | 0.0146 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.134 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 12.489 | mm | 0.05 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.134 | mm | 0.00624 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 28.135 | mm | 0.113 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.134 | mm | 0.0141 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
