# Projection zoom lens, 19 elements, 1.522 to 1 mm, f/2.5 to 2.491

- lens: US9285574B2/example-5
- source: US9285574B2
- example: Example 5, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.522 to 1
- f_number: 2.5 to 2.491
- half_field_deg: 20.45 to 29.59
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Variable magnification projection optical
system and image projection apparatus". It has 19 elements with spherical surfaces only. The focal
length is 1.522 to 1 mm at f/2.5 to 2.491, with a half field of 20.45 to 29.59 degrees. The table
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
| 1 | 1.522 | 2.5 | 20.45 | 0.269 | 1.894 | 1.443 | 1.148 | 0.928 | 0.987 | 0.013 |
| 2 | 1.234 | 2.492 | 24.71 | 0.269 | 2.963 | 0.905 | 0.618 | 1.474 | 0.441 | 0.014 |
| 3 | 1 | 2.491 | 29.59 | 0.269 | 4.164 | 0.099 | 0.223 | 1.858 | 0.057 | 0.014 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.91 | 0.396 | 1.5168 / 64.20 |  |
| 2 | 1339.51 | 0.009 | air |  |
| 3 | 5.037 | 0.173 | 1.6727 / 32.17 |  |
| 4 | 2.11 | 0.386 | air |  |
| 5 | 7.338 | 0.142 | 1.497 / 81.61 |  |
| 6 | 2.528 | 0.373 | air |  |
| 7 | -30.911 | 0.124 | 1.497 / 81.61 |  |
| 8 | 4.2 | 0.471 | air |  |
| 9 | -2.299 | 0.113 | 1.6727 / 32.17 |  |
| 10 | 38.486 | d10 | air |  |
| 11 | -5.249 | 0.262 | 1.6727 / 32.17 |  |
| 12 | -2.25 | d12 | air |  |
| 13 | 7.878 | 0.121 | 1.6727 / 32.17 |  |
| 14 | 2.937 | 0.06 | air |  |
| 15 | 2.983 | 0.324 | 1.5168 / 64.20 |  |
| 16 | -6.378 | d16 | air |  |
| 17 | 4.835 | 0.176 | 1.72342 / 37.99 |  |
| 18 | -9.197 | d18 | air |  |
| 19 | -4.453 | 0.084 | 1.437 / 95.10 |  |
| 20 | 1.797 | 0.312 | air |  |
| 21 | -2.849 | 0.083 | 1.497 / 81.61 |  |
| 22 | -11.462 | 0.212 | air |  |
| 23 | 2.965 | 0.231 | 1.54814 / 45.82 |  |
| 24 | -5.007 | 0.006 | air |  |
| 25 | infinity | d25 | air | stop |
| 26 | 9.243 | 0.17 | 1.437 / 95.10 |  |
| 27 | -2.865 | 0.197 | air |  |
| 28 | -2.003 | 0.081 | 1.8061 / 40.73 |  |
| 29 | 3.403 | 0.096 | air |  |
| 30 | 5.836 | 0.201 | 1.497 / 81.61 |  |
| 31 | -2.985 | 0.5 | air |  |
| 32 | 5.188 | 0.336 | 1.497 / 81.61 |  |
| 33 | -2.288 | 0.006 | air |  |
| 34 | 29.139 | 0.109 | 1.8061 / 40.73 |  |
| 35 | 2.388 | 0.119 | air |  |
| 36 | 3.426 | 0.204 | 1.497 / 81.61 |  |
| 37 | -13.106 | d37 | air |  |
| 38 | 2.625 | 0.226 | 1.497 / 81.61 |  |
| 39 | -77.078 | 0.511 | air |  |
| 40 | infinity | 3.307 | 1.5168 / 64.20 | plane plate |
| 41 | infinity | 0.142 | air |  |
| 42 | infinity | 0.085 | 1.48749 / 70.44 | plane plate |
| 43 | infinity | d43 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.522 | mm | 0.0152 | printed | Table 5 |
| f_2 | focal length | position 2 | 1.234 | mm | 0.0123 | printed | Table 5 |
| f_3 | focal length | position 3 | 1 | mm | 0.01 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length at the wide end (the last position) is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
