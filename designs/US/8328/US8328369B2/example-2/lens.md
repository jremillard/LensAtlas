# Projection zoom lens, 15 elements, 1 to 1.39 mm, f/2.4

- lens: US8328369B2/example-2
- source: US8328369B2
- example: Example 2, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.39
- f_number: 2.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujinon from the patent "Projecting zoom lens and projection type display
apparatus". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.39 mm at
f/2.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d16 | d20 | d27 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | not given | 1.178 | 1.232 | 0.015 | 0.015 | -0.0008525494 |
| 2 | 1.16 | 2.4 | not given | 0.751 | 1.14 | 0.335 | 0.214 | -0.003834771 |
| 3 | 1.39 | 2.4 | not given | 0.326 | 0.977 | 0.875 | 0.262 | -0.007790092 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.902 | 0.333 | 1.5182 / 58.9 |  |
| 2 | 1685.53 | 0.008 | air |  |
| 3 | 2.065 | 0.083 | 1.6204 / 60.3 |  |
| 4 | 1.137 | 0.24 | air |  |
| 5 | 3.288 | 0.072 | 1.6204 / 60.3 |  |
| 6 | 1.517 | 0.294 | air |  |
| 7 | -2.563 | 0.064 | 1.8081 / 22.8 |  |
| 8 | 2.58 | 0.42 | air |  |
| 9 | -3.618 | 0.069 | 1.5163 / 64.1 |  |
| 10 | 19.879 | 0.232 | 1.7552 / 27.5 |  |
| 11 | -2.143 | d11 | air |  |
| 12 | 3.256 | 0.18 | 1.8061 / 33.3 |  |
| 13 | -9.325 | 0.008 | air |  |
| 14 | 1.56 | 0.064 | 1.4875 / 70.2 |  |
| 15 | 1.155 | 0.774 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 20.847 | 0.098 | 1.8052 / 25.4 |  |
| 18 | 3.701 | 0.041 | air |  |
| 19 | 3.078 | 0.235 | 1.497 / 81.5 |  |
| 20 | -1.783 | d20 | air |  |
| 21 | 2.333 | 0.057 | 1.6968 / 55.5 |  |
| 22 | 1.447 | 0.265 | air |  |
| 23 | -1.105 | 0.057 | 1.804 / 46.6 |  |
| 24 | 2.6 | 0.334 | 1.618 / 63.3 |  |
| 25 | -1.539 | 0.008 | air |  |
| 26 | 5.41 | 0.351 | 1.4388 / 94.9 |  |
| 27 | -1.626 | d27 | air |  |
| 28 | 2.325 | 0.257 | 1.497 / 81.5 |  |
| 29 | -12.713 | 0.522 | air |  |
| 30 | infinity | 2.641 | 1.5163 / 64.1 | plane plate |
| 31 | infinity | 0.113 | 1.4875 / 70.2 | plane plate |
| 32 | infinity | d32 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 |
| f_2 | focal length | position 2 | 1.16 | mm | 0.00464 | printed | Table 2 |
| f_3 | focal length | position 3 | 1.39 | mm | 0.00556 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 0.909, 1.264 and 1.349 as diameters of the variable diaphragm at the three
  positions. The first agrees with F/2.4 to 1 %. The others do not: F/2.4 needs 0.96 and 1.06 there,
  so they are probably misprints.
- The table was read by an AI from the text of the patent and traced before it was taken.
