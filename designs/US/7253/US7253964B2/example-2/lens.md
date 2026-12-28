# Zoom lens, 11 elements, 6.3 to 26.88 mm, f/2.77 to 3.97

- lens: US7253964B2/example-2
- source: US7253964B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 26.88
- f_number: 2.77 to 3.97
- half_field_deg: 32.02 to 7.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 11 elements and 2
aspheric surfaces. The focal length is 6.3 to 26.88 mm at f/2.77 to 3.97, with a half field of 32.02
to 7.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.77 | 32.02 | 1.404 | 15.366 | 4.883 | 2.5593 | 0.609962 |
| 2 | 11.98 | 3.41 | 16.635 | 8.577 | 10.801 | 9.535 | 1.1192 | 0.589982 |
| 3 | 26.88 | 3.97 | 7.56 | 17.02 | 5.671 | 12.469 | 1.684 | 0.577883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.1194 | 0.95 | 1.7552 | element 1 |
| 2 | 21.333 | 4 | 1.497 | element 2 |
| 3 | -84.5256 | 0.1 | air |  |
| 4 | 27.3623 | 1.4 | 1.804 | element 3 |
| 5 | 39.1831 | d5 | air |  |
| 6 | -198.4493 | 0.8 | 1.816 | element 4 |
| 7 | 6.0301 | 2.3 | air |  |
| 8 | -17.2496 | 0.8 | 1.72916 | element 5 |
| 9 | 23.9597 | 0.1 | air |  |
| 10 | 12.3105 | 1.7 | 1.84666 | element 6 |
| 11 | -133.3487 | d11 | air |  |
| 12 | infinity | 0.4 | air | stop |
| 13 | 6.171 | 2.5 | 1.51606 | element 7, asphere |
| 14 | -17.8808 | 0.1 | air | asphere |
| 15 | 6.6043 | 2.4 | 1.497 | element 8 |
| 16 | -12.2878 | 0.8 | 1.801 | element 9 |
| 17 | 4.4511 | 0.8 | air |  |
| 18 | 16.55 | 1.3 | 1.72 | element 10 |
| 19 | -107.2453 | d19 | air |  |
| 20 | 65.8729 | 1.8 | 1.83481 | element 11 |
| 21 | -33.8068 | d21 | air |  |
| 22 | infinity | 1.65 | 1.51633 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.6476 | 1E-10 | 1.8979E-06 | -3.8881E-08 | 1E-16 |
| 14 | -6.3055 | 1E-10 | 2.2208E-06 | -1.3775E-07 | 1E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.61 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.98 | mm | 0.0479 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 26.88 | mm | 0.108 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.578 | mm | 0.0134 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
