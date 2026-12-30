# Zoom lens, 16 elements, 7.04 to 43.05 mm, f/1.2

- lens: US4298251A/table
- source: US4298251A
- example: the table in (32) in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.04 to 43.05
- f_number: 1.2
- half_field_deg: 27.81 to 4.52
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Bell &amp; Howell Company from the patent "Dual macro zoom optical system". It has 16
elements with spherical surfaces only. The focal length is 7.04 to 43.05 mm at f/1.2, with a half
field of 27.81 to 4.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 23.
- F-number: not given in the text. No expected value depends on it. Use F/1.2 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 7.04 | 1.2 | 27.81 | 1.143 | 38.405 | 1.6 | 11.4529 |
| 2 | 22.13 | 1.2 | 8.84 | 19.252 | 14.256 | 7.64 | 11.4529 |
| 3 | 43.05 | 1.2 | 4.52 | 26.411 | 2.804 | 11.933 | 11.4529 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240.7589 | 1.651 | 1.755 / 27.6 | element 1 |
| 2 | 51.1988 | 0 | air |  |
| 3 | 51.1988 | 12.7 | 1.62 / 60.4 | element 2 |
| 4 | -153.6954 | 0.1016 | air |  |
| 5 | 43.688 | 7.7978 | 1.651 / 55.9 | element 3 |
| 6 | 139.7 | d6 | air |  |
| 7 | 71.755 | 0.8128 | 1.639 / 55.4 | element 4 |
| 8 | 16.51 | 6.6294 | air |  |
| 9 | -24.003 | 0.8382 | 1.62 / 60.4 | element 5 |
| 10 | 19.1008 | 0 | air |  |
| 11 | 19.1008 | 3.5052 | 1.785 / 25.8 | element 6 |
| 12 | 59.9948 | d12 | air |  |
| 13 | 58.928 | 0.889 | 1.805 / 25.4 | element 7 |
| 14 | 21.7424 | 0 | air |  |
| 15 | 21.7424 | 5.6388 | 1.641 / 60.1 | element 8 |
| 16 | -30.226 | 0.1016 | air |  |
| 17 | 22.7203 | 3.1496 | 1.691 / 54.9 | element 9 |
| 18 | 93.1672 | d18 | air |  |
| 19 | -45.5168 | 0.7112 | 1.691 / 54.9 | element 10 |
| 20 | 12.8016 | 2.2352 | air |  |
| 21 | 14.6431 | 2.0574 | 1.805 / 25.4 | element 11 |
| 22 | 27.0256 | 11.049 | air |  |
| 23 | infinity | 3.556 | air | stop |
| 24 | 18.0848 | 3.6576 | 1.744 / 44.8 | element 12 |
| 25 | -32.8168 | 1.6002 | air |  |
| 26 | -21.9202 | 0.7112 | 1.805 / 25.4 | element 13 |
| 27 | 16.8656 | 0.7366 | air |  |
| 28 | 61.214 | 4.318 | 1.805 / 25.4 | element 14 |
| 29 | 14.5288 | 0 | air |  |
| 30 | 14.5288 | 3.2512 | 1.744 / 44.8 | element 15 |
| 31 | -26.9494 | 0.127 | air |  |
| 32 | 14.732 | 2.5654 | 1.734 / 51.7 | element 16 |
| 33 | 463.9259 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.04 | mm | 0.0282 | printed | the table in (32) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.4529 | mm | 0.04224 | printed | the table in (32) in text.md |
| f_2 | focal length | position 2 | 22.13 | mm | 0.0885 | printed | the table in (32) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 11.4529 | mm | 0.13278 | printed | the table in (32) in text.md |
| f_3 | focal length | position 3 | 43.05 | mm | 0.172 | printed | the table in (32) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 11.4529 | mm | 0.2583 | printed | the table in (32) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The signs of the radii in the table follow the maker convention: plus is convex, minus is concave,
  on either side. They are changed here to the usual rule.
- The aperture F/1.2 is that of US4230397A.
- The same glass table as in US4230397A, but the spaces are those for a distant object.
- The table also gives spaces for two macro ranges: S3 4.699, 5.08, 8.509 with S6 33.8328, 33.0708,
  23.2918 and S9 2.6162, 2.9972, 9.3472 beyond the wide-angle end; S3 19.812, 18.288, 8.509 with S6
  10.541, 12.2936, 23.2918 and S9 10.795, 10.5664, 9.3472 beyond the telephoto end. The text says
  that the closest object at both ends is 6.8 inches away and is pictured 6.8 times smaller; it does
  not say from where that counts. So these settings are not in the table of positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful value** `f_3` (calculated 42.8302): the long focal length depends strongly on indices
  with three decimals. The rounding of the printed numbers alone allows for 0.3 % (one standard
  deviation).
