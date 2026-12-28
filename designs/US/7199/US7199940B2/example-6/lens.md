# Zoom lens, 15 elements, 6.28 to 33.3 mm, f/2.9 to 4.7

- lens: US7199940B2/example-6
- source: US7199940B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 33.3
- f_number: 2.9 to 4.7
- half_field_deg: 42.55 to 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements and 2
aspheric surfaces. The focal length is 6.28 to 33.3 mm at f/2.9 to 4.7, with a half field of 42.55
to 9.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d24 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 2.9 | 42.55 | 2.2 | 20.7197 | 3.8511 | 7.2599 | 2 | 1.000138 |
| 2 | 20 | 4.1 | 15.25 | 20.0116 | 4.682 | 1.4736 | 16.5136 | 5.921 | 1.000397 |
| 3 | 33.3 | 4.7 | 9.2 | 30.1865 | 2.4 | 1.3 | 23.1922 | 4.7838 | 1.000494 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.9248 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 50.5101 | 6 | 1.816 / 46.63 | element 2 |
| 3 | 181.5798 | 0.1 | air |  |
| 4 | 40.5566 | 5 | 1.497 / 81.61 | element 3 |
| 5 | 187.2247 | d5 | air |  |
| 6 | 154.5189 | 2.3 | 1.79668 / 45.37 | element 4 |
| 7 | 7.7128 | 6.55 | air | asphere |
| 8 | -27.8647 | 0.9 | 1.804 / 46.58 | element 5 |
| 9 | 13.4648 | 2.3 | 1.84666 / 23.78 | element 6 |
| 10 | 21.8957 | 0.2 | air |  |
| 11 | 19.3217 | 3.1 | 1.84666 / 23.78 | element 7 |
| 12 | -133.2414 | d12 | air |  |
| 13 | 55.5404 | 1.3 | 1.801 / 34.96 | element 8 |
| 14 | 24.2673 | 2.3 | 1.497 / 81.61 | element 9 |
| 15 | -25.0156 | 1.2 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 10.7357 | 4.1 | 1.56384 / 60.69 | element 10 |
| 18 | -11.8874 | 1.1 | 1.72 / 50.24 | element 11 |
| 19 | 19.9745 | d19 | air |  |
| 20 | 35.0436 | 3.8 | 1.6779 / 54.89 | element 12, asphere |
| 21 | -13.3593 | 0.1 | air |  |
| 22 | 29.1998 | 2.3 | 1.48749 / 70.24 | element 13 |
| 23 | -23.6547 | 0.9 | 1.801 / 34.96 | element 14 |
| 24 | 15.3609 | d24 | air |  |
| 25 | 15.0119 | 2.5 | 1.48749 / 70.24 | element 15 |
| 26 | 46.5577 | d26 | air |  |
| 27 | infinity | 1.72 | 1.5168 / 64.2 |  |
| 28 | infinity | 1.441 | air |  |
| 29 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.3 | -7.4797E-06 | -1.3581E-07 | -4.3349E-09 | 4.879E-11 |
| 20 | 0 | -1.9526E-04 | -3.6202E-07 | 2.1862E-09 | -1.5049E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 33.3 | mm | 0.133 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
