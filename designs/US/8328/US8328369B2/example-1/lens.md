# Projection zoom lens, 15 elements, 1 to 1.29 mm, f/2

- lens: US8328369B2/example-1
- source: US8328369B2
- example: Example 1, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.29
- f_number: 2
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujinon from the patent "Projecting zoom lens and projection type display
apparatus". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.29 mm at
f/2, with a half field of 35.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 35.1 | 1.11 | 0.313 | 1.858 | 0.596 | 0.012 | -0.01370776 |
| 2 | 1.16 | 2 | not given | 0.972 | 0.884 | 1.041 | 0.677 | 0.313 | -0.01773806 |
| 3 | 1.29 | 2 | not given | 0.914 | 1.349 | 0.4 | 0.718 | 0.507 | -0.02188378 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.264 | 0.799 | 1.7725 / 49.6 |  |
| 2 | 13.604 | 0.008 | air |  |
| 3 | 3.387 | 0.2 | 1.713 / 53.9 |  |
| 4 | 1.765 | 0.658 | air |  |
| 5 | 9.242 | 0.116 | 1.7725 / 49.6 |  |
| 6 | 2.186 | 0.593 | air |  |
| 7 | -3.935 | 0.096 | 1.8052 / 25.4 |  |
| 8 | 2.711 | d8 | air |  |
| 9 | 7.704 | 0.133 | 1.8052 / 25.4 |  |
| 10 | 2.436 | 1.092 | 1.801 / 35.0 |  |
| 11 | -3.331 | 0.008 | air |  |
| 12 | 4.34 | 0.229 | 1.8052 / 25.4 |  |
| 13 | 9.445 | d13 | air |  |
| 14 | 6.29 | 0.569 | 1.6393 / 44.9 |  |
| 15 | -2.45 | 0.084 | 1.804 / 46.6 |  |
| 16 | 4.447 | d16 | air |  |
| 17 | infinity | 0 | air | stop |
| 18 | 2.097 | 0.197 | 1.497 / 81.5 |  |
| 19 | -6.554 | d19 | air |  |
| 20 | 2.077 | 0.084 | 1.5814 / 40.7 |  |
| 21 | 1.343 | 0.335 | air |  |
| 22 | -1.145 | 0.068 | 1.699 / 30.1 |  |
| 23 | 2.95 | 0.454 | 1.497 / 81.5 |  |
| 24 | -1.509 | 0.008 | air |  |
| 25 | 5.369 | 0.435 | 1.497 / 81.5 |  |
| 26 | -2.31 | d26 | air |  |
| 27 | 2.591 | 0.339 | 1.744 / 44.8 |  |
| 28 | infinity | 0.8 | air |  |
| 29 | infinity | 1.372 | 1.5163 / 64.1 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.16 | mm | 0.00464 | printed | Table 1 |
| f_3 | focal length | position 3 | 1.29 | mm | 0.00516 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 1.148, 1.222 and 1.266 as diameters of the variable diaphragm at the three
  positions. They agree with the printed F-number to about 1 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
