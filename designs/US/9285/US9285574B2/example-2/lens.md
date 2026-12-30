# Projection zoom lens, 19 elements, 1.522 to 1 mm, f/2.5 to 2.41

- lens: US9285574B2/example-2
- source: US9285574B2
- example: Example 2, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.522 to 1
- f_number: 2.5 to 2.41
- half_field_deg: 20.45 to 29.58
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Variable magnification projection optical
system and image projection apparatus". It has 19 elements with spherical surfaces only. The focal
length is 1.522 to 1 mm at f/2.5 to 2.41, with a half field of 20.45 to 29.58 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d12 | d16 | d18 | d25 | d37 | d43 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.522 | 2.5 | 20.45 | 0.259 | 1.641 | 0.96 | 1.224 | 1.206 | 1.547 | 0.014 |
| 2 | 1.234 | 2.448 | 24.71 | 0.259 | 2.533 | 0.642 | 0.666 | 1.876 | 0.86 | 0.015 |
| 3 | 1 | 2.41 | 29.58 | 0.259 | 3.643 | 0.052 | 0.23 | 2.349 | 0.303 | 0.015 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.44 | 0.406 | 1.5168 / 64.20 |  |
| 2 | 45.136 | 0.028 | air |  |
| 3 | 4.002 | 0.155 | 1.72342 / 37.99 |  |
| 4 | 2.02 | 0.419 | air |  |
| 5 | 6.503 | 0.128 | 1.497 / 81.61 |  |
| 6 | 2.353 | 0.35 | air |  |
| 7 | -1235.04 | 0.111 | 1.497 / 81.61 |  |
| 8 | 3.502 | 0.461 | air |  |
| 9 | -2.449 | 0.107 | 1.69895 / 30.05 |  |
| 10 | 262.713 | d10 | air |  |
| 11 | -4.159 | 0.203 | 1.6727 / 32.17 |  |
| 12 | -2.227 | d12 | air |  |
| 13 | 22.59 | 0.101 | 1.72825 / 28.32 |  |
| 14 | 3.907 | 0.055 | air |  |
| 15 | 3.854 | 0.273 | 1.5168 / 64.20 |  |
| 16 | -4.966 | d16 | air |  |
| 17 | 4.674 | 0.18 | 1.8061 / 33.27 |  |
| 18 | -11.801 | d18 | air |  |
| 19 | -3.812 | 0.08 | 1.497 / 81.61 |  |
| 20 | 2.191 | 0.592 | air |  |
| 21 | -2.448 | 0.118 | 1.437 / 95.10 |  |
| 22 | -7.779 | 0.097 | air |  |
| 23 | 4.671 | 0.244 | 1.54072 / 47.20 |  |
| 24 | -3.045 | 0.114 | air |  |
| 25 | infinity | d25 | air | stop |
| 26 | -14.307 | 0.162 | 1.437 / 95.10 |  |
| 27 | -2.42 | 0.095 | air |  |
| 28 | -1.962 | 0.096 | 1.8061 / 40.73 |  |
| 29 | infinity | 0.097 | air |  |
| 30 | 7.39 | 0.249 | 1.437 / 95.10 |  |
| 31 | -2.745 | 0.135 | air |  |
| 32 | 5.59 | 0.232 | 1.497 / 81.61 |  |
| 33 | -3.983 | 0.028 | air |  |
| 34 | 90.944 | 0.094 | 1.8061 / 40.73 |  |
| 35 | 2.47 | 0.137 | air |  |
| 36 | 4.279 | 0.211 | 1.497 / 81.61 |  |
| 37 | -6.144 | d37 | air |  |
| 38 | 2.677 | 0.293 | 1.497 / 81.61 |  |
| 39 | -68.387 | 0.511 | air |  |
| 40 | infinity | 3.306 | 1.5168 / 64.20 | plane plate |
| 41 | infinity | 0.142 | air |  |
| 42 | infinity | 0.085 | 1.48749 / 70.44 | plane plate |
| 43 | infinity | d43 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.522 | mm | 0.0152 | printed | Table 2 |
| f_2 | focal length | position 2 | 1.234 | mm | 0.0123 | printed | Table 2 |
| f_3 | focal length | position 3 | 1 | mm | 0.01 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length at the wide end (the last position) is 1.
- Misprint corrected: the index of the first glass in group 1B (surface 11) is printed as 1.64769,
  that of example 1, but its Abbe number 32.17 belongs to a glass of 1.67270. With 1.67270 the
  printed focal lengths and the printed power of the group (0.1473) come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
