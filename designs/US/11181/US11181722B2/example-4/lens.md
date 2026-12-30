# Projection zoom lens, 21 elements, 28.59 to 36.852 mm, f/2.5 to 2.534

- lens: US11181722B2/example-4
- source: US11181722B2
- example: Example 4, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.59 to 36.852
- f_number: 2.5 to 2.534
- half_field_deg: 38.072 to 31.21
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection optical system and projector".
It has 21 elements with spherical surfaces only. The focal length is 28.59 to 36.852 mm at f/2.5 to
2.534, with a half field of 38.072 to 31.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d16 | d18 | d23 | d30 | d44 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.59 | 2.5 | 38.072 | 21.015 | 70.71 | 3.498 | 43.52 | 20.726 |
| 2 | 32.417 | 2.508 | 34.476 | 33.931 | 49.943 | 11.04 | 38.435 | 26.122 |
| 3 | 36.852 | 2.534 | 31.21 | 42.114 | 33.357 | 20.456 | 31.24 | 32.303 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.631 | 8.8 | 1.72342 / 37.95 |  |
| 2 | 86.345 | 29.13 | air |  |
| 3 | 257.983 | 7.4 | 1.72342 / 37.95 |  |
| 4 | 91.15 | 29.155 | air |  |
| 5 | 149.674 | 25.531 | 1.834 / 37.16 |  |
| 6 | -264.723 | 0.3 | air |  |
| 7 | 984.697 | 5.4 | 1.7859 / 44.20 |  |
| 8 | 81.564 | 21.315 | air |  |
| 9 | -719.084 | 7 | 1.54072 / 47.23 |  |
| 10 | -337.848 | 7.404 | air |  |
| 11 | 113 | 4.6 | 1.7552 / 27.53 |  |
| 12 | 78.142 | 2.589 | air |  |
| 13 | 81.329 | 29.455 | 1.51633 / 64.14 |  |
| 14 | -99.833 | 0.3 | air |  |
| 15 | -309.03 | 3.8 | 1.497 / 81.61 |  |
| 16 | 106.787 | d16 | air |  |
| 17 | -169.902 | 3.2 | 1.497 / 81.61 |  |
| 18 | 81.054 | d18 | air |  |
| 19 | infinity | 15 | air |  |
| 20 | 134.765 | 7 | 1.51633 / 64.14 |  |
| 21 | -252.058 | 0.3 | air |  |
| 22 | 122.381 | 5.5 | 1.8061 / 40.93 |  |
| 23 | 1949.511 | d23 | air |  |
| 24 | -181.609 | 3.2 | 1.437 / 95.10 |  |
| 25 | 60.264 | 8.63 | air |  |
| 26 | -82.925 | 3.2 | 1.437 / 95.10 |  |
| 27 | 111.289 | 1.213 | air |  |
| 28 | 86.169 | 8 | 1.53172 / 48.84 |  |
| 29 | -112.121 | 10 | air |  |
| 30 | infinity | d30 | air | stop |
| 31 | 106.816 | 9.885 | 1.497 / 81.61 |  |
| 32 | -101.838 | 8.666 | air |  |
| 33 | -65.26 | 2.8 | 1.883 / 40.80 |  |
| 34 | 193.485 | 15 | air |  |
| 35 | 231.21 | 10.33 | 1.497 / 81.61 |  |
| 36 | -85.267 | 0.3 | air |  |
| 37 | 138.813 | 10.619 | 1.437 / 95.10 |  |
| 38 | -117.874 | 0.6 | air |  |
| 39 | 260.561 | 3.3 | 1.883 / 40.80 |  |
| 40 | 67.885 | 10 | air |  |
| 41 | 115.518 | 8.183 | 1.437 / 95.10 |  |
| 42 | infinity | 10 | air |  |
| 43 | 86.285 | 10.425 | 1.497 / 81.61 |  |
| 44 | -466.146 | d44 | air |  |
| 45 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 46 | infinity | 5 | air |  |
| 47 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 48 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.59 | mm | 0.114 | printed | Table 4 |
| f_2 | focal length | position 2 | 32.417 | mm | 0.13 | printed | Table 4 |
| f_3 | focal length | position 3 | 36.852 | mm | 0.147 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 24 has the printed radius -81.609. The printed focal length of its group (-142.690), the
  focal lengths and the image place at all three positions need -181.609, which also makes the
  picture sharp; a digit was lost. The corrected value is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
