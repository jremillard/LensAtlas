# Projection zoom lens, 17 elements, 1 to 1.29 mm, f/2.6

- lens: US8179607B2/example-1
- source: US8179607B2
- example: Example 1, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.29
- f_number: 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection-type display
apparatus". It has 17 elements with spherical surfaces only. The focal length is 1 to 1.29 mm at
f/2.6. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d14 | d19 | d21 | d22 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.6 | not given | 0.616 | 2.159 | 0.1 | 0.895 | 0.05 | -0.004881307 |
| 2 | 1.16 | 2.6 | not given | 0.455 | 1.499 | 0.922 | 0.512 | 0.432 | -0.007071376 |
| 3 | 1.29 | 2.6 | not given | 0.38 | 1.009 | 1.486 | 0.216 | 0.729 | -0.00918943 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.461 | 0.333 | 1.7725 / 49.6 |  |
| 2 | 122.899 | 0.008 | air |  |
| 3 | 3.619 | 0.1 | 1.497 / 81.5 |  |
| 4 | 1.793 | 0.283 | air |  |
| 5 | 5.13 | 0.084 | 1.497 / 81.5 |  |
| 6 | 2.114 | 0.417 | air |  |
| 7 | -3.026 | 0.074 | 1.8052 / 25.4 |  |
| 8 | -451.435 | 0.248 | air |  |
| 9 | 8.227 | 0.241 | 1.5174 / 52.4 |  |
| 10 | -2.803 | 0.008 | air |  |
| 11 | 8.67 | 0.066 | 1.497 / 81.5 |  |
| 12 | 1.722 | 0.272 | air |  |
| 13 | -2.401 | 0.07 | 1.497 / 81.5 |  |
| 14 | 3.299 | d14 | air |  |
| 15 | -3.495 | 0.06 | 1.801 / 35.0 |  |
| 16 | 2.06 | 0.291 | 1.5955 / 39.2 |  |
| 17 | -2.29 | 0.234 | air |  |
| 18 | 3.023 | 0.19 | 1.6477 / 33.8 |  |
| 19 | -7.46 | d19 | air |  |
| 20 | 3.518 | 0.145 | 1.497 / 81.5 |  |
| 21 | -17.957 | d21 | air |  |
| 22 | infinity | d22 | air | stop |
| 23 | 2.606 | 0.052 | 1.5814 / 40.7 |  |
| 24 | 1.656 | 0.309 | air |  |
| 25 | -1.087 | 0.058 | 1.8348 / 42.7 |  |
| 26 | 8.614 | 0.233 | 1.497 / 81.5 |  |
| 27 | -1.514 | 0.006 | air |  |
| 28 | 149.785 | 0.316 | 1.4388 / 94.9 |  |
| 29 | -1.6 | 0.006 | air |  |
| 30 | 10.527 | 0.237 | 1.497 / 81.5 |  |
| 31 | -2.366 | d31 | air |  |
| 32 | 3.187 | 0.178 | 1.497 / 81.5 |  |
| 33 | -29.588 | 1.644 | air |  |
| 34 | infinity | 1.541 | 1.5163 / 64.1 | plane plate |
| 35 | infinity | d35 | air |  |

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

- The patent prints 0.486 as the diameter of the aperture stop. By the F-number and the lens table
  the diameter is 0.96 to 0.97, so the printed value is about the radius.
- The patent scales all lengths so that the focal length of the first position is 1.
- Misprint corrected: the index of surface 18 is printed as 1.0477, 1.6477 is meant (Abbe number
  33.8). Only then do the focal lengths fit and is the image sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
