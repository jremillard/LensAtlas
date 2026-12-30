# Projection zoom lens, 16 elements, 96.104 to 153.324 mm, f/2.501 to 2.512

- lens: US12007539B2/example-1
- source: US12007539B2
- example: Example 1, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 96.104 to 153.324
- f_number: 2.501 to 2.512
- half_field_deg: 10.338 to 6.47
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Panasonic from the patent "Projection lens system and image projection
device". It has 16 elements with spherical surfaces only. The focal length is 96.104 to 153.324 mm
at f/2.501 to 2.512, with a half field of 10.338 to 6.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d33 |
|---|---|---|---|---|---|---|
| 1 | 96.104 | 2.501 | 10.338 | 2 | 40.628 | 21.142 |
| 2 | 121.346 | 2.509 | 8.181 | 18.014 | 20.706 | 25.051 |
| 3 | 153.324 | 2.512 | 6.47 | 34.713 | 2.748 | 26.309 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 331.504 | 2.9 | 1.5927 / 35.4 |  |
| 2 | 105.508 | 3.67 | air |  |
| 3 | 216.617 | 4.746 | 1.497 / 81.6 |  |
| 4 | 4352.007 | 0.2 | air |  |
| 5 | 93.901 | 9.56 | 1.497 / 81.6 |  |
| 6 | -697.051 | d6 | air |  |
| 7 | 98.815 | 8.53 | 1.5927 / 35.4 |  |
| 8 | 1301.894 | 16.459 | air |  |
| 9 | 1167.887 | 2 | 1.48749 / 70.4 |  |
| 10 | 58.216 | 4.911 | air |  |
| 11 | -124.358 | 2 | 1.48749 / 70.4 |  |
| 12 | 54.578 | 5.674 | air |  |
| 13 | -83.067 | 2 | 1.48749 / 70.4 |  |
| 14 | 433.395 | 3.482 | air |  |
| 15 | 103.919 | 3.857 | 1.618 / 63.4 |  |
| 16 | 1451.726 | d16 | air |  |
| 17 | infinity | 14.982 | air | stop |
| 18 | 228.055 | 5.733 | 1.59282 / 68.6 |  |
| 19 | -136.309 | 1.873 | air |  |
| 20 | -81.892 | 2.2 | 1.673 / 38.3 |  |
| 21 | -139.756 | 30.731 | air |  |
| 22 | 55.722 | 11.015 | 1.497 / 81.6 |  |
| 23 | -214.04 | 12.331 | air |  |
| 24 | -240.897 | 2.2 | 1.7433 / 49.2 |  |
| 25 | 66.509 | 2.908 | air |  |
| 26 | 130.57 | 7.715 | 1.59282 / 68.6 |  |
| 27 | -96.97 | 14.043 | air |  |
| 28 | -44.44 | 2.2 | 1.51823 / 58.9 |  |
| 29 | 73.917 | 2.421 | air |  |
| 30 | 89.203 | 13.182 | 1.497 / 81.6 |  |
| 31 | -67.925 | 2.425 | air |  |
| 32 | 93.576 | 9.258 | 1.59282 / 68.6 |  |
| 33 | -604.424 | d33 | air |  |
| 34 | infinity | 95 | 1.5168 / 64.2 | plane plate |
| 35 | infinity | 3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 96.104 | mm | 0.384 | printed | Table 1 |
| f_2 | focal length | position 2 | 121.346 | mm | 0.485 | printed | Table 1 |
| f_3 | focal length | position 3 | 153.324 | mm | 0.613 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table ends with the glass block and prints no distance behind it. At all three zoom positions
  of all three examples the light comes to a focus 3.00 mm behind the block (2.995 to 3.005 mm), so
  3 mm is used here. The table prints no other number for it.
- The table was read by an AI from the text of the patent and traced before it was taken.
