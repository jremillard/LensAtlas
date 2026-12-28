# Zoom lens, 9 elements, 5.31 to 25.03 mm, f/4.02 to 6.07

- lens: US8253845B2/example-3
- source: US8253845B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.31 to 25.03
- f_number: 4.02 to 6.07
- half_field_deg: 40.4 to 8.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 5.31 to 25.03 mm at f/4.02 to 6.07, with a
half field of 40.4 to 8.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.31 | 4.02 | 40.4 | 0.3 | 9.016 | 4.115 | 3.011 | 0.000371 |
| 2 | 11.53 | 4.84 | 18.75 | 5.757 | 3.194 | 4.74 | 5.302 | -0.000863 |
| 3 | 25.03 | 6.07 | 8.55 | 11.551 | 0.644 | 10.923 | 3.13 | -0.003578 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.361 | 0.65 | 1.94595 / 17.98 | element 1 |
| 2 | 14.9 | 2.37 | 1.83481 / 42.71 | element 2 |
| 3 | -76275.7647 | d3 | air |  |
| 4 | 211.3483 | 0.54 | 1.90366 / 31.32 | element 3 |
| 5 | 4.7637 | 1.68 | air |  |
| 6 | infinity | 0.51 | 1.834 / 37.16 | element 4 |
| 7 | 8.8409 | 0.1 | air |  |
| 8 | 6.7887 | 2.04 | 1.94595 / 17.98 | element 5 |
| 9 | 42.7101 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 3.6076 | 3.01 | 1.58313 / 59.38 | element 6 |
| 12 | -9.7956 | 0.5 | 1.92286 / 18.9 | element 7 |
| 13 | 534706488.798 | 0.17 | air |  |
| 14 | 5 | 1 | 1.50957 / 56.38 | element 8, asphere |
| 15 | 3.0642 | d15 | air | asphere |
| 16 | 7.981 | 1.85 | 1.62041 / 60.29 | element 9 |
| 17 | 19.4303 | d17 | air |  |
| 18 | infinity | 0.85 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -17.5127932 | 6.13761685E-04 | 1.49324058E-02 | -2.09820853E-02 | 1.17530957E-02 | -7.28205247E-04 | -2.71494274E-03 | -2.37205117E-03 |
| 15 | -1.97751321 | 7.11684812E-03 | -2.1038566E-02 | 4.26044348E-02 | -3.97185672E-02 | 1.11239388E-02 | 4.92454546E-03 | -2.56481402E-03 |

| surface | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|
| 14 | 1.93576934E-03 | 8.62713918E-04 | -2.45473505E-04 | -4.97682684E-04 | 1.79388663E-04 |
| 15 | -4.09892994E-05 | -3.63990306E-04 | 1.01275876E-04 | 1.62294655E-04 | -5.38829476E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.31 | mm | 0.0212 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 11.53 | mm | 0.0461 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 25.03 | mm | 0.1 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
