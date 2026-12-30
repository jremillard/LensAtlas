# Projection zoom lens, 18 elements, 1.453 to 1 mm, f/2.5 to 2.325

- lens: US9285574B2/example-4
- source: US9285574B2
- example: Example 4, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.453 to 1
- f_number: 2.5 to 2.325
- half_field_deg: 16.93 to 23.85
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Variable magnification projection optical
system and image projection apparatus". It has 18 elements with spherical surfaces only. The focal
length is 1.453 to 1 mm at f/2.5 to 2.325, with a half field of 16.93 to 23.85 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d14 | d21 | d33 | d41 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.453 | 2.5 | 16.93 | 0.322 | 0.276 | 0.109 | 1.164 | 0.235 | 1.095 | 0.011 |
| 2 | 1.206 | 2.411 | 20.14 | 0.322 | 0.408 | 0.546 | 0.595 | 0.741 | 0.589 | 0.011 |
| 3 | 1 | 2.325 | 23.85 | 0.322 | 0.652 | 0.829 | 0.068 | 1.235 | 0.095 | 0.011 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.825 | 0.332 | 1.58913 / 61.25 |  |
| 2 | infinity | 0.007 | air |  |
| 3 | 4.542 | 0.115 | 1.497 / 81.61 |  |
| 4 | 1.276 | 0.431 | air |  |
| 5 | infinity | 0.091 | 1.497 / 81.61 |  |
| 6 | 2.288 | 0.385 | air |  |
| 7 | -1.835 | 0.08 | 1.7552 / 27.53 |  |
| 8 | 16.304 | d8 | air |  |
| 9 | -3.393 | 0.177 | 1.56732 / 42.84 |  |
| 10 | -1.593 | d10 | air |  |
| 11 | 3.531 | 0.166 | 1.58913 / 61.25 |  |
| 12 | infinity | d12 | air |  |
| 13 | 3.36 | 0.15 | 1.834 / 37.34 |  |
| 14 | infinity | d14 | air |  |
| 15 | 3.327 | 0.071 | 1.437 / 95.10 |  |
| 16 | 1.281 | 0.2 | air |  |
| 17 | -1.617 | 0.071 | 1.497 / 81.61 |  |
| 18 | 3.85 | 0.69 | air |  |
| 19 | 5.551 | 0.133 | 1.70154 / 41.15 |  |
| 20 | -3.143 | 0.221 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | -3.47 | 0.146 | 1.497 / 81.61 |  |
| 23 | -1.3 | 0.066 | air |  |
| 24 | -1.214 | 0.066 | 1.8061 / 40.73 |  |
| 25 | -6.632 | 0.093 | air |  |
| 26 | 7.8 | 0.172 | 1.497 / 81.61 |  |
| 27 | -2.194 | 0.211 | air |  |
| 28 | infinity | 0.155 | 1.497 / 81.61 |  |
| 29 | -2.827 | 0.349 | air |  |
| 30 | infinity | 0.077 | 1.8061 / 40.73 |  |
| 31 | 2.203 | 0.08 | air |  |
| 32 | 2.865 | 0.168 | 1.497 / 81.61 |  |
| 33 | -6.632 | d33 | air |  |
| 34 | 4.052 | 0.121 | 1.497 / 81.61 |  |
| 35 | -39.194 | 0.137 | air |  |
| 36 | 2.609 | 0.15 | 1.497 / 81.61 |  |
| 37 | infinity | 0.398 | air |  |
| 38 | infinity | 2.576 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 0.111 | air |  |
| 40 | infinity | 0.066 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | d41 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.453 | mm | 0.0145 | printed | Table 4 |
| f_2 | focal length | position 2 | 1.206 | mm | 0.0121 | printed | Table 4 |
| f_3 | focal length | position 3 | 1 | mm | 0.01 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length at the wide end (the last position) is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
