# Zoom lens, 7 elements, 3.213 to 8.496 mm, f/2.8 to 5.05

- lens: US8085477B2/example-2
- source: US8085477B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.213 to 8.496
- f_number: 2.8 to 5.05
- half_field_deg: 38.5 to 14.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length
is 3.213 to 8.496 mm at f/2.8 to 5.05, with a half field of 38.5 to 14.55 degrees. The table gives 3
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
| 1 | 3.2131 | 2.8 | 38.5 | 4.06134 | 0.69508 | 2.10742 | 0.31857 |
| 2 | 5.21317 | 3.6183 | 23.2 | 1.79429 | 3.01778 | 1.66759 | 0.31856 |
| 3 | 8.49616 | 5.05 | 14.55 | 0.49852 | 6.0102 | 0.79513 | 0.31823 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.9285 | 0.6 | 1.48749 / 70.23 | element 1, asphere |
| 2 | 2.1229 | 0.4 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 2.4985 | d3 | air | asphere |
| 4 | infinity | -0.1006 | air | stop |
| 5 | 1.4744 | 0.5 | 1.53071 / 55.69 | element 3, asphere |
| 6 | 3.6242 | 0.1 | 1.63387 / 23.38 | element 4 |
| 7 | 1.4702 | 0.5211 | air | asphere |
| 8 | 2.9167 | 0.7 | 1.53071 / 55.69 | element 5, asphere |
| 9 | -6.9978 | d9 | air |  |
| 10 | -5.5014 | 0.9 | 1.53071 / 55.69 | element 6 |
| 11 | -2.2031 | d11 | air | asphere |
| 12 | -2.5245 | 0.4 | 1.53071 / 55.69 | element 7, conic |
| 13 | 2898.475 | 0.2 | air |  |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 4.0067 | -1.0996E-02 | 7.9874E-04 | -9.6596E-06 |
| 2 | -0.234 | -1.0294E-03 | -9.1702E-03 | 1.2784E-03 |
| 3 | -0.09 | -2.1661E-02 | -1.7442E-03 | 4.614E-04 |
| 5 | -2.8754 | 3.6798E-02 | -1.3732E-02 | 0 |
| 7 | 0 | -1.0439E-01 | 1.5871E-02 | -2.0184E-02 |
| 8 | -0.3013 | -3.0387E-02 | -2.0499E-03 | -1.4035E-03 |
| 11 | -2.3743 | -8.1979E-03 | 7.4444E-04 | -6.2238E-05 |
| 12 | -1.7555 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.2131 | mm | 0.0129 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.31857 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 5.21317 | mm | 0.0209 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.31856 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 8.49616 | mm | 0.034 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.31823 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
