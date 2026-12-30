# Zoom lens, 10 elements, 6 to 12 mm, f/2.8 to 3.8

- lens: US5910860A/example-3
- source: US5910860A
- example: Example 3, TABLE 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 12
- f_number: 2.8 to 3.8
- half_field_deg: 27.3 to 14.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements
with spherical surfaces only. The focal length is 6 to 12 mm at f/2.8 to 3.8, with a half field of
27.3 to 14.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d9 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.8 | 27.3 | 11.58 | 6.53 | 1 | -0.001154869 |
| 2 | 8.5 | 3.1 | 19.7 | 5.25 | 4.62 | 2.92 | -0.01069885 |
| 3 | 12 | 3.8 | 14.1 | 2.15 | 1.94 | 5.6 | -0.01160433 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.441 | 4.2 | 1.48749 / 70.2 | element 1 |
| 2 | 907.066 | 1.1 | air |  |
| 3 | 38.132 | 1 | 1.816 / 46.6 | element 2 |
| 4 | 6.019 | 2.39 | air |  |
| 5 | -1691.96 | 0.9 | 1.7725 / 49.6 | element 3 |
| 6 | 15.728 | 0.99 | air |  |
| 7 | 10.3 | 2.2 | 1.84666 / 23.8 | element 4 |
| 8 | 21.944 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 31.076 | 1.95 | 1.804 / 46.6 | element 5 |
| 11 | -20.705 | 0.1 | air |  |
| 12 | 9.059 | 3.99 | 1.61772 / 49.8 | element 6 |
| 13 | -10.508 | 5.02 | 1.80518 / 25.4 | element 7 |
| 14 | 6.552 | 1.42 | air |  |
| 15 | -49.412 | 2.19 | 1.816 / 46.6 | element 8 |
| 16 | -15.867 | 0.4 | air |  |
| 17 | 10.277 | 2.21 | 1.7725 / 49.6 | element 9 |
| 18 | 39.241 | d18 | air |  |
| 19 | infinity | 5 | 1.51633 / 64.1 | element 10 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | Example 3, TABLE 3 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.034 | printed | Example 3, TABLE 3 in text.md |
| f_3 | focal length | position 3 | 12 | mm | 0.048 | printed | Example 3, TABLE 3 in text.md |
| fg1 | focal length of group 1, surfaces 1 to 8 |  | -14.829 | mm | 0.05 | printed | heading of TABLE 3 in text.md |
| fg2 | focal length of group 2, surfaces 10 to 18 |  | 11.353 | mm | 0.05 | printed | heading of TABLE 3 in text.md |
| fe1 | focal length of the first element, surfaces 1 and 2 |  | 32.173 | mm | 0.1 | printed | heading of TABLE 3 in text.md |
| ex_1 | distance from the exit pupil to the image | position 1 | 129.92 | mm | 1.3 | printed | heading of TABLE 3 in text.md, EX |
| ex_2 | distance from the exit pupil to the image | position 2 | 50.31 | mm | 0.503 | printed | heading of TABLE 3 in text.md, EX |
| ex_3 | distance from the exit pupil to the image | position 3 | 32.11 | mm | 0.321 | printed | heading of TABLE 3 in text.md, EX |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two surfaces are the cover glass of the sensor; the sensor lies behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
