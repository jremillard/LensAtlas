# Projection zoom lens, 16 elements, 1 to 1.33 mm, f/2

- lens: US8328369B2/example-5
- source: US8328369B2
- example: Example 5, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.33
- f_number: 2
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujinon from the patent "Projecting zoom lens and projection type display
apparatus". It has 16 elements with spherical surfaces only. The focal length is 1 to 1.33 mm at
f/2, with a half field of 37.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d15 | d18 | d21 | d28 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 37.6 | 0.632 | 0.205 | 1.827 | 0.085 | 0.012 | -0.009022453 |
| 2 | 1.1 | 2 | not given | 0.564 | 0.516 | 1.349 | 0.116 | 0.215 | -0.01112487 |
| 3 | 1.33 | 2 | not given | 0.486 | 1.118 | 0.386 | 0.176 | 0.595 | -0.01652166 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.034 | 0.949 | 1.804 / 46.6 |  |
| 2 | 9.431 | 0.008 | air |  |
| 3 | 3.997 | 0.193 | 1.713 / 53.9 |  |
| 4 | 1.932 | 0.636 | air |  |
| 5 | 4.455 | 0.147 | 1.713 / 53.9 |  |
| 6 | 2.012 | 0.648 | air |  |
| 7 | -10.955 | 0.128 | 1.8052 / 25.4 |  |
| 8 | 2.186 | 0.567 | air |  |
| 9 | -4.684 | 0.116 | 1.497 / 81.5 |  |
| 10 | 9.227 | d10 | air |  |
| 11 | 52.857 | 0.409 | 1.8052 / 25.4 |  |
| 12 | -5.153 | 0.008 | air |  |
| 13 | 4.611 | 0.135 | 1.8052 / 25.4 |  |
| 14 | 2.38 | 1.196 | 1.6935 / 53.2 |  |
| 15 | -3.935 | d15 | air |  |
| 16 | 6.169 | 0.668 | 1.6034 / 38.0 |  |
| 17 | -2.662 | 0.116 | 1.804 / 46.6 |  |
| 18 | 3.95 | d18 | air |  |
| 19 | infinity | 0.271 | air | stop |
| 20 | 2.101 | 0.696 | 1.7234 / 38.0 |  |
| 21 | -9.739 | d21 | air |  |
| 22 | 1.469 | 0.098 | 1.6034 / 38.0 |  |
| 23 | 1.144 | 0.48 | air |  |
| 24 | -1.46 | 0.19 | 1.8052 / 25.4 |  |
| 25 | 2.537 | 0.371 | 1.497 / 81.5 |  |
| 26 | -1.935 | 0.271 | air |  |
| 27 | 15.34 | 0.299 | 1.6204 / 60.3 |  |
| 28 | -2.858 | d28 | air |  |
| 29 | 2.498 | 0.44 | 1.6204 / 60.3 |  |
| 30 | -15.538 | 0.775 | air |  |
| 31 | infinity | 1.211 | 1.5163 / 64.1 | plane plate |
| 32 | infinity | 0.116 | 1.4875 / 70.2 | plane plate |
| 33 | infinity | d33 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 5 |
| f_2 | focal length | position 2 | 1.1 | mm | 0.0044 | printed | Table 5 |
| f_3 | focal length | position 3 | 1.33 | mm | 0.00532 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 1.250, 1.296 and 1.382 as diameters of the variable diaphragm at the three
  positions. They agree with the printed F-number to about 1 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
