# Projection zoom lens, 15 elements, 1 to 1.33 mm, f/2.4

- lens: US8328369B2/example-6
- source: US8328369B2
- example: Example 6, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.33
- f_number: 2.4
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujinon from the patent "Projecting zoom lens and projection type display
apparatus". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.33 mm at
f/2.4, with a half field of 34.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | 34.4 | 0.659 | 0.241 | 1.432 | 0.655 | 0.012 | 0.002412458 |
| 2 | 1.1 | 2.4 | not given | 0.603 | 0.469 | 1.059 | 0.705 | 0.163 | 0.0005911187 |
| 3 | 1.33 | 2.4 | not given | 0.538 | 0.972 | 0.252 | 0.75 | 0.486 | -0.006254349 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.904 | 0.583 | 1.6968 / 55.5 |  |
| 2 | 16.513 | 0.008 | air |  |
| 3 | 2.955 | 0.132 | 1.713 / 53.9 |  |
| 4 | 1.526 | 0.492 | air |  |
| 5 | 6.609 | 0.109 | 1.713 / 53.9 |  |
| 6 | 1.772 | 0.562 | air |  |
| 7 | -2.502 | 0.089 | 1.744 / 44.8 |  |
| 8 | 2.619 | d8 | air |  |
| 9 | 5.262 | 0.111 | 1.8052 / 25.4 |  |
| 10 | 2.425 | 0.809 | 1.7725 / 49.6 |  |
| 11 | -2.702 | 0.008 | air |  |
| 12 | 2.781 | 0.274 | 1.67 / 47.2 |  |
| 13 | 11.994 | d13 | air |  |
| 14 | 5.712 | 0.373 | 1.62 / 36.3 |  |
| 15 | -2.253 | 0.078 | 1.804 / 46.6 |  |
| 16 | 3.101 | d16 | air |  |
| 17 | infinity | 0.213 | air | stop |
| 18 | 2.555 | 0.141 | 1.67 / 47.2 |  |
| 19 | -6.635 | d19 | air |  |
| 20 | 1.682 | 0.054 | 1.6477 / 33.8 |  |
| 21 | 1.196 | 0.268 | air |  |
| 22 | -0.981 | 0.062 | 1.7174 / 29.5 |  |
| 23 | 3.474 | 0.346 | 1.497 / 81.5 |  |
| 24 | -1.345 | 0.008 | air |  |
| 25 | 5.938 | 0.364 | 1.497 / 81.5 |  |
| 26 | -1.789 | d26 | air |  |
| 27 | 3.149 | 0.268 | 1.7859 / 44.2 |  |
| 28 | -13.663 | 0.763 | air |  |
| 29 | infinity | 1.215 | 1.5163 / 64.1 | plane plate |
| 30 | infinity | 0.116 | 1.4875 / 70.2 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 6 |
| f_2 | focal length | position 2 | 1.1 | mm | 0.0044 | printed | Table 6 |
| f_3 | focal length | position 3 | 1.33 | mm | 0.00532 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 0.895, 0.928 and 0.980 as diameters of the variable diaphragm at the three
  positions. They agree with the printed F-number to about 1 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
