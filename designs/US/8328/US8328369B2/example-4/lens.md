# Projection zoom lens, 14 elements, 1 to 1.33 mm, f/2.4

- lens: US8328369B2/example-4
- source: US8328369B2
- example: Example 4, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.33
- f_number: 2.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujinon from the patent "Projecting zoom lens and projection type display
apparatus". It has 14 elements with spherical surfaces only. The focal length is 1 to 1.33 mm at
f/2.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | not given | 0.781 | 0.345 | 0.381 | 0.031 | 0.156 | -0.01069937 |
| 2 | 1.1 | 2.4 | not given | 0.659 | 0.307 | 0.298 | 0.148 | 0.28 | -0.01198715 |
| 3 | 1.33 | 2.4 | not given | 0.455 | 0.156 | 0.167 | 0.436 | 0.475 | -0.01402579 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.076 | 0.382 | 1.713 / 53.9 |  |
| 2 | 21.403 | 0.078 | air |  |
| 3 | 2.927 | 0.086 | 1.5891 / 61.1 |  |
| 4 | 1.035 | 0.457 | air |  |
| 5 | -3.109 | 0.07 | 1.7432 / 49.3 |  |
| 6 | 1.615 | d6 | air |  |
| 7 | -2.215 | 0.07 | 1.8052 / 25.4 |  |
| 8 | 1.673 | 0.484 | 1.8061 / 40.9 |  |
| 9 | -2.168 | 0.007 | air |  |
| 10 | 2.582 | 0.319 | 1.8052 / 25.4 |  |
| 11 | -5.074 | d11 | air |  |
| 12 | 1.873 | 0.427 | 1.5163 / 64.1 |  |
| 13 | -1.533 | 0.063 | 1.7432 / 49.3 |  |
| 14 | 1.659 | d14 | air |  |
| 15 | 1.727 | 0.363 | 1.497 / 81.5 |  |
| 16 | -1.858 | d16 | air |  |
| 17 | infinity | 0.313 | air | stop |
| 18 | 1.418 | 0.047 | 1.5163 / 64.1 |  |
| 19 | 0.864 | 0.241 | air |  |
| 20 | -0.637 | 0.047 | 1.8061 / 33.3 |  |
| 21 | 4.541 | 0.322 | 1.497 / 81.5 |  |
| 22 | -0.852 | 0.006 | air |  |
| 23 | 13.758 | 0.337 | 1.497 / 81.5 |  |
| 24 | -1.222 | d24 | air |  |
| 25 | 2.737 | 0.273 | 1.713 / 53.9 |  |
| 26 | -4.776 | 0.493 | air |  |
| 27 | infinity | 0.98 | 1.5163 / 64.1 | plane plate |
| 28 | infinity | 0.141 | air |  |
| 29 | infinity | 0.094 | 1.4875 / 70.2 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 |
| f_2 | focal length | position 2 | 1.1 | mm | 0.0044 | printed | Table 4 |
| f_3 | focal length | position 3 | 1.33 | mm | 0.00532 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 0.342, 0.349 and 0.361 as diameters of the variable diaphragm at the three
  positions. By the F-number and the lens table the diameters are 0.68, 0.69 and 0.72, so the
  printed values are the radii.
- The table was read by an AI from the text of the patent and traced before it was taken.
