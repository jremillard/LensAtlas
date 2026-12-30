# Wide-angle zoom lens for a compact camera, 10 elements, 28.9577 to 81.0813 mm, f/3.6 to 7

- lens: US5867325A/embodiment-2
- source: US5867325A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9577 to 81.0813
- f_number: 3.6 to 7
- half_field_deg: 37.13 to 14.76
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact camera on 35 mm film, with a field of about 75 degrees at the
short end. Groups of negative, positive and negative power. 10 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 28.9577 | 3.6 | 37.13 | 19.0243 | 10.403 | 13.2561 |
| 2 | 45.0452 | 4.88 | 25.37 | 10.3967 | 6.9591 | 27.5897 |
| 3 | 81.0813 | 7 | 14.76 | 1.9305 | 4.4088 | 55.6423 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -305.9674 | 1.416 | 1.79668 / 45.37 | element 1 |
| 2 | 17.3432 | 4.707 | air |  |
| 3 | 23.4997 | 3.861 | 1.80458 / 25.50 | element 2 |
| 4 | 60.5091 | d4 | air |  |
| 5 | 28.2215 | 3.861 | 1.58913 / 61.09 | element 3 |
| 6 | -33.3708 | 1.287 | 1.86074 / 23.01 | element 4 |
| 7 | -71.4381 | 2.574 | air |  |
| 8 | 15.2185 | 2.831 | 1.58913 / 61.09 | element 5 |
| 9 | 52.5879 | 1.287 | air |  |
| 10 | -68.6486 | 1.287 | 1.84042 / 43.35 | element 6 |
| 11 | 12.5237 | 3.827 | 1.51680 / 64.10 | element 7 |
| 12 | -71.712 | 0.257 | air |  |
| 13 | 239.3287 | 1.965 | 1.69680 / 55.60 | element 8 |
| 14 | -41.9365 | 0.644 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -35.9648 | 2.573 | 1.74000 / 28.19 | element 9 |
| 17 | -18.916 | 3.846 | air |  |
| 18 | -12.0798 | 1.544 | 1.78797 / 47.47 | element 10 |
| 19 | -55.2593 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9577 | mm | 0.1158 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 45.0452 | mm | 0.1802 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 81.0813 | mm | 0.3243 | printed | Table 2 in text.md |
| bf_1 | back focal distance | position 1 | 13.2561 | mm | 0.03 | printed | Table 2 in text.md |
| bf_2 | back focal distance | position 2 | 27.5897 | mm | 0.041 | printed | Table 2 in text.md |
| bf_3 | back focal distance | position 3 | 55.6423 | mm | 0.083 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 2 prints 28.2251 for the radius of surface 5, table 6 prints 28.2215. The second number is
  right: with it all focal lengths and image distances agree to five digits.
- Table 6 of the patent prints the same lens again (embodiment 6 there), focused by moving a part of
  its second group.
- The table was read by an AI from the text of the patent and traced before it was taken.
