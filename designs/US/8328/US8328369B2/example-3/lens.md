# Projection zoom lens, 17 elements, 1 to 1.33 mm, f/2

- lens: US8328369B2/example-3
- source: US8328369B2
- example: Example 3, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.33
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujinon from the patent "Projecting zoom lens and projection type display
apparatus". It has 17 elements with spherical surfaces only. The focal length is 1 to 1.33 mm at
f/2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 | d17 | d21 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | not given | 0.754 | 0.018 | 1.603 | 0.041 | 0.171 | 0.0004732359 |
| 2 | 1.1 | 2 | not given | 0.576 | 0.281 | 0.986 | 0.47 | 0.274 | -0.002169209 |
| 3 | 1.33 | 2 | not given | 0.317 | 0.018 | 0.453 | 1.231 | 0.568 | -0.008840639 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.21 | 0.9 | 1.755 / 52.3 |  |
| 2 | 11.142 | 0.008 | air |  |
| 3 | 3.955 | 0.191 | 1.618 / 63.3 |  |
| 4 | 2.082 | 0.835 | air |  |
| 5 | 20.048 | 0.133 | 1.8052 / 25.4 |  |
| 6 | 2.238 | 0.418 | air |  |
| 7 | 12.268 | 0.114 | 1.7292 / 54.7 |  |
| 8 | 2.791 | 0.548 | air |  |
| 9 | -4.099 | 0.114 | 1.497 / 81.5 |  |
| 10 | 5.291 | d10 | air |  |
| 11 | -13.127 | 0.26 | 1.834 / 37.2 |  |
| 12 | -4.194 | 0.861 | air |  |
| 13 | 7.963 | 0.617 | 1.6056 / 43.7 |  |
| 14 | -4.03 | d14 | air |  |
| 15 | 3.087 | 0.756 | 1.8052 / 25.4 |  |
| 16 | -3.085 | 0.114 | 1.8467 / 23.8 |  |
| 17 | 2.87 | d17 | air |  |
| 18 | -11.742 | 0.095 | 1.5174 / 52.4 |  |
| 19 | 22.577 | 0.008 | air |  |
| 20 | 4.556 | 0.336 | 1.618 / 63.3 |  |
| 21 | -4.836 | d21 | air |  |
| 22 | infinity | 0.515 | air | stop |
| 23 | -7.361 | 0.069 | 1.5955 / 39.2 |  |
| 24 | 1.894 | 0.061 | air |  |
| 25 | 4.988 | 0.155 | 1.7292 / 54.7 |  |
| 26 | -2.956 | 0.113 | air |  |
| 27 | -1.131 | 0.084 | 1.8061 / 33.3 |  |
| 28 | 5.907 | 0.342 | 1.4388 / 94.9 |  |
| 29 | -1.373 | 0.171 | air |  |
| 30 | 14.505 | 0.46 | 1.497 / 81.5 |  |
| 31 | -1.684 | d31 | air |  |
| 32 | 3.976 | 0.428 | 1.804 / 46.6 |  |
| 33 | -8.325 | 0.883 | air |  |
| 34 | infinity | 1.309 | 1.5163 / 64.1 | plane plate |
| 35 | infinity | d35 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_2 | focal length | position 2 | 1.1 | mm | 0.0044 | printed | Table 3 |
| f_3 | focal length | position 3 | 1.33 | mm | 0.00532 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 1.005, 1.018 and 1.057 as diameters of the variable diaphragm at the three
  positions. They agree with the printed F-number to about 1 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
