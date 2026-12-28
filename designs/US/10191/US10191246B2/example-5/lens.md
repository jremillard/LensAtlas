# Zoom lens, 16 elements, 32.5 to 61.43 mm, f/4.12

- lens: US10191246B2/example-5
- source: US10191246B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.5 to 61.43
- f_number: 4.12
- half_field_deg: 40.1 to 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 5 aspheric surfaces. The focal length is 32.5 to 61.43 mm at f/4.12, with a half field
of 40.1 to 23.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d21 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 32.5 | 4.12 | 40.1 | 0.6 | 9.23 | 13.52 | 1.9 | 1.07 | 0.000808 |
| 2 | 44.69 | 4.12 | 30.8 | 8.34 | 8.26 | 6.74 | 3.27 | 9.69 | 0.014334 |
| 3 | 61.43 | 4.12 | 23.4 | 20.79 | 7.42 | 1.78 | 4.72 | 17.35 | 0.009076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.7754 | 1.7 | 1.85896 / 22.73 | element 1 |
| 2 | 52.0478 | 7.4642 | 1.83481 / 42.72 | element 2 |
| 3 | 188.1509 | d3 | air |  |
| 4 | 89.5547 | 1.35 | 1.95375 / 32.32 | element 3 |
| 5 | 20.6803 | 0.491 | 1.63351 / 23.63 | element 4 |
| 6 | 19.0808 | 10.4897 | air | asphere |
| 7 | -90.8178 | 1.211 | 1.497 / 81.61 | element 5 |
| 8 | 28.9712 | 6.3958 | 1.85478 / 24.8 | element 6 |
| 9 | -358.8867 | d9 | air |  |
| 10 | -38.3379 | 1.1991 | 1.70154 / 41.15 | element 7 |
| 11 | -89.4971 | d11 | air |  |
| 12 | 22.558 | 6.0687 | 1.43875 / 94.66 | element 8 |
| 13 | -45.9389 | 1.9003 | air |  |
| 14 | infinity | 3.7883 | air | stop |
| 15 | -246.0773 | 1.9509 | 1.73077 / 40.51 | element 9, asphere |
| 16 | 490.8369 | 2.1732 | air | asphere |
| 17 | infinity | 1.3004 | 1.6398 / 34.57 | element 10 |
| 18 | 47.8031 | 3.5803 | air |  |
| 19 | 51.0576 | 1.4104 | 1.5168 / 64.2 | element 11 |
| 20 | 22.9372 | 8.7164 | 1.497 / 81.54 | element 12 |
| 21 | -20.6845 | d21 | air |  |
| 22 | 136.0368 | 4.1318 | 1.58313 / 59.38 | element 13, asphere |
| 23 | 46.3244 | 12.5596 | air | asphere |
| 24 | -16.4687 | 1.2001 | 1.80809 / 22.76 | element 14 |
| 25 | -23.83 | d25 | air |  |
| 26 | -61.9961 | 5.3734 | 1.95375 / 32.32 | element 15 |
| 27 | -34.7463 | 1.52 | 1.51742 / 52.43 | element 16 |
| 28 | -47.7612 | 26.4841 | air |  |
| 29 | infinity | 3.25 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | -0.3196846 | -2.4285175E-07 | -1.5042719E-06 | 2.5825715E-07 | -3.8567287E-09 | -3.8647591E-09 | 3.6456382E-10 | 3.3739748E-12 |
| 15 | -5.9177377 | -3.0801057E-05 | -6.1529002E-06 | 1.0319654E-06 | 7.5278648E-08 | -3.3404744E-08 | 1.473389E-09 | 3.7129886E-10 |
| 16 | -6.000009 | 5.5824147E-06 | -5.6670822E-06 | 7.0376381E-07 | 2.2673817E-07 | -6.0972509E-08 | 4.279593E-09 | 2.0064779E-10 |
| 22 | -3.1438898 | 1.9661972E-05 | -3.3734769E-07 | -3.0841786E-07 | 1.2727396E-07 | -2.1357159E-08 | 2.169007E-09 | -1.2888661E-10 |
| 23 | -0.15200678 | 2.4379562E-05 | -1.6718058E-06 | 2.0028145E-07 | 7.0378998E-09 | -3.2488253E-09 | 3.2416235E-10 | 4.8145771E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | -1.4857781E-12 | 4.0698937E-16 | 3.4080141E-15 | 1.5107046E-16 | -1.9218734E-17 | 4.2171193E-19 |
| 15 | -2.365569E-11 | -6.0945343E-12 | 1.0446855E-12 | -7.2629039E-14 | 2.7044627E-15 | -4.7512983E-17 |
| 16 | -2.8538145E-11 | -1.7376139E-13 | -1.7549799E-13 | 4.8123649E-14 | -3.237885E-15 | 6.969397E-17 |
| 22 | -1.9716045E-13 | 8.1180808E-13 | -6.2744662E-14 | 1.496454E-15 | 2.432723E-17 | -1.2280738E-18 |
| 23 | -4.0743293E-12 | 2.8971612E-13 | -6.177173E-15 | 1.0134753E-15 | -1.1874785E-16 | 3.528606E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.5 | mm | 0.13 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 44.69 | mm | 0.179 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 61.43 | mm | 0.246 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
