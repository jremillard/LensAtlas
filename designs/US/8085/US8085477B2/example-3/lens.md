# Zoom lens, 7 elements, 3.213 to 8.496 mm, f/2.67 to 4.9

- lens: US8085477B2/example-3
- source: US8085477B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.213 to 8.496
- f_number: 2.67 to 4.9
- half_field_deg: 38.5 to 14.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length
is 3.213 to 8.496 mm at f/2.67 to 4.9, with a half field of 38.5 to 14.55 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.21274 | 2.6664 | 38.5 | 3.84488 | 0.69533 | 2.09893 | 0.3184 |
| 2 | 5.21545 | 3.4954 | 23.1 | 1.74737 | 3.16771 | 1.63108 | 0.31819 |
| 3 | 8.49566 | 4.9 | 14.55 | 0.4985 | 6.21872 | 0.79564 | 0.31743 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0778 | 0.6 | 1.48749 / 70.23 | element 1, asphere |
| 2 | 2.0762 | 0.4 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 2.4441 | d3 | air | asphere |
| 4 | infinity | -0.1007 | air | stop |
| 5 | 1.4617 | 0.5 | 1.53071 / 55.69 | element 3, asphere |
| 6 | 4.0227 | 0.1 | 1.63387 / 23.38 | element 4 |
| 7 | 1.4488 | 0.4458 | air | asphere |
| 8 | 3.777 | 0.7 | 1.7432 / 49.34 | element 5, asphere |
| 9 | -11.6433 | d9 | air |  |
| 10 | -6.3244 | 0.9 | 1.53071 / 55.69 | element 6 |
| 11 | -2.2852 | d11 | air | asphere |
| 12 | -2.9817 | 0.4 | 1.53071 / 55.69 | element 7, conic |
| 13 | 4387.4018 | 0.2 | air |  |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 4.0063 | -1.1576E-02 | 8.3869E-04 | -7.0337E-06 |
| 2 | -0.2695 | 2.7897E-04 | -1.0745E-02 | 1.6887E-03 |
| 3 | -0.0896 | -2.2372E-02 | -2.3166E-03 | 6.3363E-04 |
| 5 | -2.7639 | 3.4158E-02 | -1.4938E-02 | 0 |
| 7 | 0 | -1.0725E-01 | 8.8637E-03 | -2.3989E-02 |
| 8 | -0.2757 | -2.0655E-02 | -2.8481E-03 | -4.9408E-03 |
| 11 | -2.4884 | -7.9658E-03 | 6.7559E-04 | -5.4115E-05 |
| 12 | -1.7439 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.21274 | mm | 0.0129 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.3184 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 5.21545 | mm | 0.0209 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.31819 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 8.49566 | mm | 0.034 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.31743 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
