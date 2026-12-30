# Zoom lens, 11 elements, 6 to 12 mm, f/2.8 to 3.8

- lens: US5910860A/example-2
- source: US5910860A
- example: Example 2, TABLE 2 in text.md
- type: zoom lens
- elements: 11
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

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements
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

| position | focal length | F-number | half field (deg) | d8 | d9 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.8 | 27.3 | 12.17 | 7.39 | 2.22 | 0.01886613 |
| 2 | 8.5 | 3.1 | 19.7 | 5.34 | 5.41 | 4.2 | 0.02004508 |
| 3 | 12 | 3.8 | 14.1 | 1.95 | 2.64 | 6.97 | 0.02074389 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.252 | 4.2 | 1.48749 / 70.2 | element 1 |
| 2 | -500.886 | 0.64 | air |  |
| 3 | 32.822 | 1 | 1.816 / 46.6 | element 2 |
| 4 | 6.249 | 3 | air |  |
| 5 | -36.462 | 0.9 | 1.7725 / 49.6 | element 3 |
| 6 | 31.77 | 1 | air |  |
| 7 | 13.171 | 2.2 | 1.84666 / 23.8 | element 4 |
| 8 | 34.834 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 15.065 | 2.13 | 1.804 / 46.6 | element 5 |
| 11 | -27.6 | 0.1 | air |  |
| 12 | 10.698 | 2.08 | 1.618 / 63.4 | element 6 |
| 13 | -63.439 | 0.23 | air |  |
| 14 | -21.324 | 0.9 | 1.80518 / 25.4 | element 7 |
| 15 | 16.011 | 3.09 | air |  |
| 16 | 13.27 | 0.9 | 1.84666 / 23.8 | element 8 |
| 17 | 7.193 | 1.57 | air |  |
| 18 | 35.053 | 2 | 1.816 / 46.6 | element 9 |
| 19 | -31.74 | 0.32 | air |  |
| 20 | 11.075 | 1.95 | 1.7725 / 49.6 | element 10 |
| 21 | 18.01 | d21 | air |  |
| 22 | infinity | 5 | 1.51633 / 64.1 | element 11 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | Example 2, TABLE 2 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.034 | printed | Example 2, TABLE 2 in text.md |
| f_3 | focal length | position 3 | 12 | mm | 0.048 | printed | Example 2, TABLE 2 in text.md |
| fg1 | focal length of group 1, surfaces 1 to 8 |  | -15.069 | mm | 0.05 | printed | heading of TABLE 2 in text.md |
| fg2 | focal length of group 2, surfaces 10 to 21 |  | 11.922 | mm | 0.05 | printed | heading of TABLE 2 in text.md |
| fe1 | focal length of the first element, surfaces 1 and 2 |  | 36.221 | mm | 0.1 | printed | heading of TABLE 2 in text.md |
| ex_1 | distance from the exit pupil to the image | position 1 | 103.32 | mm | 1.03 | printed | heading of TABLE 2 in text.md, EX |
| ex_2 | distance from the exit pupil to the image | position 2 | 48.29 | mm | 0.483 | printed | heading of TABLE 2 in text.md, EX |
| ex_3 | distance from the exit pupil to the image | position 3 | 32.46 | mm | 0.325 | printed | heading of TABLE 2 in text.md, EX |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two surfaces are the cover glass of the sensor; the sensor lies behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
