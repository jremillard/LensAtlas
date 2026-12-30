# Projection zoom lens, 15 elements, 1 to 1.33 mm, f/2

- lens: US8328369B2/example-7
- source: US8328369B2
- example: Example 7, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.33
- f_number: 2
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujinon from the patent "Projecting zoom lens and projection type display
apparatus". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.33 mm at
f/2, with a half field of 34.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d13 | d16 | d19 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 34.3 | 0.237 | 1.669 | 0.805 | 0.012 | -0.0008203701 |
| 2 | 1.1 | 2 | not given | 0.569 | 1.187 | 0.819 | 0.147 | -0.003548793 |
| 3 | 1.33 | 2 | not given | 1.131 | 0.271 | 0.852 | 0.468 | -0.01106882 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.45 | 0.616 | 1.804 / 46.6 |  |
| 2 | 9.314 | 0.01 | air |  |
| 3 | 2.58 | 0.132 | 1.7292 / 54.7 |  |
| 4 | 1.487 | 0.55 | air |  |
| 5 | 6.811 | 0.108 | 1.804 / 46.6 |  |
| 6 | 1.466 | 0.638 | air |  |
| 7 | -2.353 | 0.089 | 1.744 / 44.8 |  |
| 8 | 3.241 | 0.36 | air |  |
| 9 | 5.388 | 0.11 | 1.8052 / 25.4 |  |
| 10 | 2.266 | 0.779 | 1.788 / 47.4 |  |
| 11 | -2.556 | 0.008 | air |  |
| 12 | 2.837 | 0.284 | 1.5174 / 52.4 |  |
| 13 | 25.096 | d13 | air |  |
| 14 | 7.725 | 0.326 | 1.6398 / 34.5 |  |
| 15 | -2.661 | 0.077 | 1.804 / 46.6 |  |
| 16 | 3.812 | d16 | air |  |
| 17 | infinity | 0.193 | air | stop |
| 18 | 2.37 | 0.144 | 1.744 / 44.8 |  |
| 19 | -10.107 | d19 | air |  |
| 20 | 1.475 | 0.054 | 1.6727 / 32.1 |  |
| 21 | 1.144 | 0.276 | air |  |
| 22 | -1.046 | 0.062 | 1.7283 / 28.5 |  |
| 23 | 3.209 | 0.34 | 1.497 / 81.5 |  |
| 24 | -1.499 | 0.008 | air |  |
| 25 | 8.852 | 0.335 | 1.497 / 81.5 |  |
| 26 | -1.832 | d26 | air |  |
| 27 | 2.726 | 0.299 | 1.744 / 44.8 |  |
| 28 | -12.055 | 0.761 | air |  |
| 29 | infinity | 1.212 | 1.5163 / 64.1 | plane plate |
| 30 | infinity | 0.116 | 1.4875 / 70.2 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 7 |
| f_2 | focal length | position 2 | 1.1 | mm | 0.0044 | printed | Table 7 |
| f_3 | focal length | position 3 | 1.33 | mm | 0.00532 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 0.955, 0.976 and 1.027 as diameters of the variable diaphragm at the three
  positions. They fit F/2.4 at all positions, but the text prints F/2.00, which needs 1.14, 1.16 and
  1.22. The F-number of the text is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
