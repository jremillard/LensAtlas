# Projection zoom lens, 19 elements, 1.522 to 1 mm, f/2.5

- lens: US9285574B2/example-6
- source: US9285574B2
- example: Example 6, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.522 to 1
- f_number: 2.5
- half_field_deg: 20.45 to 29.58
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Variable magnification projection optical
system and image projection apparatus". It has 19 elements with spherical surfaces only. The focal
length is 1.522 to 1 mm at f/2.5, with a half field of 20.45 to 29.58 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d14 | d16 | d23 | d35 | d43 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.522 | 2.5 | 20.45 | 0.581 | 1.493 | 1.064 | 1.197 | 0.369 | 1.919 | 0.013 |
| 2 | 1.234 | 2.492 | 24.71 | 0.269 | 2.963 | 0.905 | 0.618 | 1.474 | 0.441 | 0.014 |
| 3 | 1 | 2.5 | 29.58 | 0.269 | 4.164 | 0.099 | 0.223 | 1.858 | 0.057 | 0.013 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.266 | 0.395 | 1.5168 / 64.20 |  |
| 2 | -68.988 | 0.009 | air |  |
| 3 | 4.409 | 0.161 | 1.65844 / 50.85 |  |
| 4 | 1.955 | 0.457 | air |  |
| 5 | 12.704 | 0.13 | 1.497 / 81.61 |  |
| 6 | 2.499 | 0.567 | air |  |
| 7 | -2.813 | 0.116 | 1.8061 / 33.27 |  |
| 8 | 11.406 | d8 | air |  |
| 9 | -3.62 | 0.182 | 1.64769 / 33.84 |  |
| 10 | -2.228 | d10 | air |  |
| 11 | 18.145 | 0.121 | 1.7552 / 27.53 |  |
| 12 | 3.246 | 0.065 | air |  |
| 13 | 3.365 | 0.357 | 1.65844 / 50.85 |  |
| 14 | -6.462 | d14 | air |  |
| 15 | 4.846 | 0.211 | 1.8061 / 33.27 |  |
| 16 | -10.392 | d16 | air |  |
| 17 | -6.155 | 0.081 | 1.437 / 95.10 |  |
| 18 | 1.98 | 0.284 | air |  |
| 19 | -2.276 | 0.105 | 1.497 / 81.61 |  |
| 20 | -6.594 | 0.815 | air |  |
| 21 | 5.184 | 0.19 | 1.51823 / 58.96 |  |
| 22 | -3.809 | 0.114 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | -24.988 | 0.156 | 1.437 / 95.10 |  |
| 25 | -2.374 | 0.133 | air |  |
| 26 | -1.722 | 0.08 | 1.7725 / 49.62 |  |
| 27 | -140179.337 | 0.369 | air |  |
| 28 | 7.142 | 0.281 | 1.437 / 95.10 |  |
| 29 | -2.307 | 0.006 | air |  |
| 30 | 28.423 | 0.185 | 1.497 / 81.61 |  |
| 31 | -3.245 | 0.023 | air |  |
| 32 | 25.97 | 0.097 | 1.8061 / 40.73 |  |
| 33 | 1.929 | 0.086 | air |  |
| 34 | 2.172 | 0.233 | 1.497 / 81.61 |  |
| 35 | 50.581 | d35 | air |  |
| 36 | 7.555 | 0.111 | 1.497 / 81.61 |  |
| 37 | infinity | 0.028 | air |  |
| 38 | 2.963 | 0.198 | 1.497 / 81.61 |  |
| 39 | infinity | 0.511 | air |  |
| 40 | infinity | 3.307 | 1.5168 / 64.20 | plane plate |
| 41 | infinity | 0.142 | air |  |
| 42 | infinity | 0.085 | 1.48749 / 70.44 | plane plate |
| 43 | infinity | d43 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.522 | mm | 0.0152 | printed | Table 6 |
| f_2 | focal length | position 2 | 1.234 | mm | 0.0123 | printed | Table 6 |
| f_3 | focal length | position 3 | 1 | mm | 0.01 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length at the wide end (the last position) is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
