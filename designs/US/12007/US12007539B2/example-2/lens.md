# Projection zoom lens, 16 elements, 105.656 to 162.89 mm, f/2.501 to 2.512

- lens: US12007539B2/example-2
- source: US12007539B2
- example: Example 2, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 105.656 to 162.89
- f_number: 2.501 to 2.512
- half_field_deg: 9.406 to 6.091
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Panasonic from the patent "Projection lens system and image projection
device". It has 16 elements with spherical surfaces only. The focal length is 105.656 to 162.89 mm
at f/2.501 to 2.512, with a half field of 9.406 to 6.091 degrees. The table gives 3 positions.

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
| 1 | 105.656 | 2.501 | 9.406 | 4.03 | 37.267 | 18.199 |
| 2 | 121.368 | 2.506 | 8.184 | 12.833 | 25.577 | 21.086 |
| 3 | 162.89 | 2.512 | 6.091 | 32.371 | 3.126 | 23.999 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 343.326 | 2.9 | 1.5927 / 35.3 |  |
| 2 | 104.407 | 3.826 | air |  |
| 3 | 223.282 | 4.777 | 1.497 / 81.6 |  |
| 4 | 24532.389 | 0.2 | air |  |
| 5 | 92.876 | 9.797 | 1.497 / 81.6 |  |
| 6 | -620.634 | d6 | air |  |
| 7 | 96.948 | 10.521 | 1.5927 / 35.3 |  |
| 8 | 1004.855 | 16.386 | air |  |
| 9 | 896.379 | 2 | 1.48749 / 70.4 |  |
| 10 | 58.337 | 5.368 | air |  |
| 11 | -124.437 | 2 | 1.48749 / 70.4 |  |
| 12 | 51.137 | 6.455 | air |  |
| 13 | -81.968 | 2 | 1.48749 / 70.4 |  |
| 14 | 646.363 | 1.05 | air |  |
| 15 | 88.685 | 3.842 | 1.62041 / 60.3 |  |
| 16 | 349.302 | d16 | air |  |
| 17 | infinity | 12.22 | air | stop |
| 18 | 260.012 | 15 | 1.59282 / 68.6 |  |
| 19 | -117.028 | 1.687 | air |  |
| 20 | -80.318 | 2.2 | 1.673 / 38.3 |  |
| 21 | -140.353 | 25.798 | air |  |
| 22 | 55.081 | 12.252 | 1.497 / 81.6 |  |
| 23 | -210.792 | 11.499 | air |  |
| 24 | -210.629 | 2.2 | 1.717 / 47.9 |  |
| 25 | 65.081 | 2.739 | air |  |
| 26 | 116.664 | 14.972 | 1.59282 / 68.6 |  |
| 27 | -98.585 | 13.341 | air |  |
| 28 | -44.32 | 2.2 | 1.5168 / 64.2 |  |
| 29 | 67.8 | 1.191 | air |  |
| 30 | 74.079 | 14.081 | 1.497 / 81.6 |  |
| 31 | -68.602 | 6.817 | air |  |
| 32 | 97.392 | 11.549 | 1.59282 / 68.6 |  |
| 33 | -882.068 | d33 | air |  |
| 34 | infinity | 95 | 1.5168 / 64.2 | plane plate |
| 35 | infinity | 3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105.656 | mm | 0.423 | printed | Table 4 |
| f_2 | focal length | position 2 | 121.368 | mm | 0.485 | printed | Table 4 |
| f_3 | focal length | position 3 | 162.89 | mm | 0.652 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table ends with the glass block and prints no distance behind it. At all three zoom positions
  of all three examples the light comes to a focus 3.00 mm behind the block (2.995 to 3.005 mm), so
  3 mm is used here. The table prints no other number for it.
- The table was read by an AI from the text of the patent and traced before it was taken.
