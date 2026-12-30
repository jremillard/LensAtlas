# Zoom lens, 14 elements, 100 to 192 mm, f/4 to 4.5

- lens: US4687302A/example-2
- source: US4687302A
- example: Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 192
- f_number: 4 to 4.5
- half_field_deg: 23.8 to 13
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 100 to 192 mm at f/4 to 4.5, with a half field of 23.8 to 13
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d19 | d25 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 23.8 | 91.362 | 8.972 | 2.043 | 74.03638 |
| 2 | 150 | not given | not given | 28.951 | 8.384 | 38.877 | 74.00918 |
| 3 | 192 | 4.5 | 13 | 2.378 | 5.871 | 73.327 | 74.08436 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.85 | 6.03 | 1.834 / 37.2 | element 1 |
| 2 | 68.82 | 16.35 | air |  |
| 3 | -458.53 | 4.51 | 1.49831 / 65 | element 2 |
| 4 | 274.35 | 6.11 | air |  |
| 5 | 98.76 | 7.11 | 1.80518 / 25.4 | element 3 |
| 6 | 207.38 | d6 | air |  |
| 7 | 106.09 | 6.56 | 1.72916 / 54.7 | element 4 |
| 8 | 805.39 | 0.18 | air |  |
| 9 | 63.09 | 7.09 | 1.72916 / 54.7 | element 5 |
| 10 | 126.21 | 0.21 | air |  |
| 11 | 52.05 | 6.01 | 1.52542 / 64.5 | element 6 |
| 12 | 62.25 | 6.95 | air |  |
| 13 | 181.12 | 5.55 | 1.78472 / 25.7 | element 7 |
| 14 | 41.63 | 9.53 | air |  |
| 15 | infinity | 0.96 | air | stop |
| 16 | 214.44 | 7.42 | 1.52542 / 64.5 | element 8 |
| 17 | -250.71 | 2.01 | air |  |
| 18 | 67.46 | 7.63 | 1.51821 / 65 | element 9 |
| 19 | 115.86 | d19 | air |  |
| 20 | -1485.62 | 7.88 | 1.65128 / 38.3 | element 10 |
| 21 | -74.56 | 1.18 | air |  |
| 22 | -79.4 | 5.68 | 1.6516 / 58.6 | element 11 |
| 23 | 48.99 | 2.02 | air |  |
| 24 | 57.2 | 8.58 | 1.64 / 60.1 | element 12 |
| 25 | 711.14 | d25 | air |  |
| 26 | 2170.29 | 5.69 | 1.60342 / 38 | element 13 |
| 27 | 90.92 | 9.54 | 1.62299 / 58.2 | element 14 |
| 28 | -334.02 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 1.56 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 2.34 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 2.99 | printed | Example 2 in text.md |
| f_I | focal length of lens group 1 |  | -198.263 | mm | 3.09 | printed | component focal lengths below the table, text.md |
| f_II | focal length of lens group 2 |  | 103.912 | mm | 1.62 | printed | component focal lengths below the table, text.md |
| f_III | focal length of lens group 3 |  | -392.094 | mm | 6.12 | printed | component focal lengths below the table, text.md |
| f_IV | focal length of lens group 4 |  | 425.346 | mm | 6.63 | printed | component focal lengths below the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives focal lengths of 100.5, 151.4 and 194.5 mm, up to 1.3 % more than printed. The
  focal lengths of all four lens groups agree with the printed ones within 0.1 %, and the image
  stays in the same place within 0.08 mm. So the table is right, and the printed focal lengths are
  rounded or belong to a slightly different setting.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0042 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
