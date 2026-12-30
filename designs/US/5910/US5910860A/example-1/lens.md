# Zoom lens, 10 elements, 6 to 12 mm, f/2.8 to 3.7

- lens: US5910860A/example-1
- source: US5910860A
- example: Example 1, TABLE 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 12
- f_number: 2.8 to 3.7
- half_field_deg: 27.2 to 14.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements
with spherical surfaces only. The focal length is 6 to 12 mm at f/2.8 to 3.7, with a half field of
27.2 to 14.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surface numbers count the stop; the patent does not.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.8 | 27.2 | 12.48 | 6.25 | 1.34 | 0.01291888 |
| 2 | 8.5 | 3.1 | 19.7 | 5.33 | 4.44 | 3.15 | 0.01459962 |
| 3 | 12 | 3.7 | 14.2 | 1.6 | 1.9 | 5.69 | 0.01023519 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.291 | 4.17 | 1.48749 / 70.2 | element 1 |
| 2 | -180.022 | 0.5 | air |  |
| 3 | 45.628 | 1 | 1.83481 / 42.7 | element 2 |
| 4 | 5.94 | 2.47 | air |  |
| 5 | -30.638 | 0.9 | 1.816 / 46.6 | element 3 |
| 6 | 61.24 | 0.54 | air |  |
| 7 | 11.876 | 2.15 | 1.84666 / 23.8 | element 4 |
| 8 | 31.598 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 11.377 | 2.24 | 1.804 / 46.6 | element 5 |
| 11 | -23.698 | 0.1 | air |  |
| 12 | 8.29 | 1.99 | 1.618 / 63.4 | element 6 |
| 13 | 125.277 | 0.29 | air |  |
| 14 | -18.481 | 0.9 | 1.80518 / 25.4 | element 7 |
| 15 | 12.032 | 2.17 | air |  |
| 16 | 12.115 | 0.9 | 1.84666 / 23.8 | element 8 |
| 17 | 5.172 | 2.15 | air |  |
| 18 | 9.866 | 2.46 | 1.804 / 46.6 | element 9 |
| 19 | -25.016 | d19 | air |  |
| 20 | infinity | 5 | 1.51633 / 64.1 | element 10 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | Example 1, TABLE 1 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.034 | printed | Example 1, TABLE 1 in text.md |
| f_3 | focal length | position 3 | 12 | mm | 0.048 | printed | Example 1, TABLE 1 in text.md |
| fg1 | focal length of group 1, surfaces 1 to 8 |  | -15.878 | mm | 0.05 | printed | heading of TABLE 1 in text.md |
| fg2 | focal length of group 2, surfaces 10 to 19 |  | 11.507 | mm | 0.05 | printed | heading of TABLE 1 in text.md |
| fe1 | focal length of the first element, surfaces 1 and 2 |  | 29.115 | mm | 0.1 | printed | heading of TABLE 1 in text.md |
| ex_1 | distance from the exit pupil to the image | position 1 | 156.45 | mm | 1.56 | printed | heading of TABLE 1 in text.md, EX |
| ex_2 | distance from the exit pupil to the image | position 2 | 55.53 | mm | 0.555 | printed | heading of TABLE 1 in text.md, EX |
| ex_3 | distance from the exit pupil to the image | position 3 | 34.07 | mm | 0.341 | printed | heading of TABLE 1 in text.md, EX |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two surfaces are the cover glass of the sensor; the sensor lies behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
