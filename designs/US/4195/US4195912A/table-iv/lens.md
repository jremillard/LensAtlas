# Zoom lens, 7 elements, 1 to 1.8472 mm, f/3.5 to 4.5

- lens: US4195912A/table-iv
- source: US4195912A
- example: TABLE IV in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.8472
- f_number: 3.5 to 4.5
- half_field_deg: 25.25 to 14.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 1 to 1.8472 mm at f/3.5 to 4.5, with a half field
of 25.25 to 14.25 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 25.25 | 0.8247 | 1.2852 |
| 2 | 1.8472 | 4.5 | 14.25 | 0.0226 | 1.8366 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9525 | 0.0348 | 1.62374 / 47 | element 1 |
| 2 | 0.464 | 0.1993 | air |  |
| 3 | -3.0373 | 0.0261 | 1.62041 / 60.3 | element 2 |
| 4 | 1.05166 | 0.0043 | air |  |
| 5 | 0.71438 | 0.1042 | 1.7452 / 38.3 | element 3 |
| 6 | 3.7443 | d6 | air |  |
| 7 | 0.97824 | 0.0695 | 1.6779 / 55.5 | element 4 |
| 8 | -6.2048 | 0.0043 | air |  |
| 9 | 0.57913 | 0.0869 | 1.6779 / 55.5 | element 5 |
| 10 | 1.78741 | 0.1042 | air |  |
| 11 | -2.64838 | 0.0261 | 1.74077 / 27.7 | element 6 |
| 12 | 0.49925 | 0.1303 | air |  |
| 13 | 7.00545 | 0.1216 | 1.6393 / 45 | element 7 |
| 14 | -0.78971 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE IV in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.2852 | mm | 0.003 | printed | TABLE IV in text.md |
| f_2 | focal length | position 2 | 1.8472 | mm | 0.00739 | printed | TABLE IV in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.8366 | mm | 0.003 | printed | TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 7 is printed as 0.79824. Used here: 0.97824, as in the claims. With it both
  focal lengths and both image distances fit within 0.1 %; without it they are 24 % off.
- All lengths are for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
