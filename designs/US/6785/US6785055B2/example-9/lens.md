# Zoom lens, 16 elements, 20.1 to 23.5 mm, f/2.97 to 3

- lens: US6785055B2/example-9
- source: US6785055B2
- example: Example 9 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.1 to 23.5
- f_number: 2.97 to 3
- half_field_deg: 26.25 to 30
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 20.1 to 23.5 mm at f/2.97 to 3, with a half field of
26.25 to 30 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d13 | d15 | d22 | d28 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 23.5 | 2.97 | 26.25 | 8 | 5 | 17 | 21 | 8.6 | 0.526 |
| 2 | 21.8 | 2.98 | 28 | 8.139 | 14.897 | 9.964 | 25 | 4.6 | 0.526 |
| 3 | 20.1 | 3 | 30 | 8.747 | 24.759 | 2.494 | 29 | 0.6 | 0.526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.585 | 3.8 | 1.62041 | element 1 |
| 2 | 44.703 | 8 | air |  |
| 3 | 98.975 | 3.5 | 1.713 | element 2 |
| 4 | 46.71 | 9.7 | air |  |
| 5 | -1527.207 | 6.5 | 1.744 | element 3 |
| 6 | -71.833 | 0.2 | air |  |
| 7 | 100.293 | 2.7 | 1.618 | element 4 |
| 8 | 35.625 | 15.5 | air |  |
| 9 | -30.347 | 2.5 | 1.618 | element 5 |
| 10 | -39.987 | d10 | air |  |
| 11 | -49.434 | 1.8 | 1.71736 | element 6 |
| 12 | 306.872 | 10 | 1.7725 | element 7 |
| 13 | -41.284 | d13 | air |  |
| 14 | 84.145 | 5.2 | 1.805 | element 8 |
| 15 | 5043.373 | d15 | air |  |
| 16 | 2627.707 | 1.4 | 1.618 | element 9 |
| 17 | 29.115 | 3.3 | air |  |
| 18 | 54.653 | 2.8 | 1.7552 | element 10 |
| 19 | 213.662 | 5.5 | air |  |
| 20 | -40.728 | 2.5 | 1.62004 | element 11 |
| 21 | -34.056 | 14.8 | air |  |
| 22 | infinity | d22 | air | stop |
| 23 | -269.004 | 6.7 | 1.4931 | element 12 |
| 24 | -32.073 | 1.2 | air |  |
| 25 | -36.756 | 1.9 | 1.8061 | element 13 |
| 26 | 160.778 | 3 | air |  |
| 27 | -190.364 | 7 | 1.4931 | element 14 |
| 28 | -37.692 | d28 | air |  |
| 29 | 193.765 | 6 | 1.4931 | element 15 |
| 30 | -72.488 | 0.2 | air |  |
| 31 | 55.839 | 6.4 | 1.4931 | element 16 |
| 32 | -645.299 | 25.8 | air |  |
| 33 | infinity | 32.5 | 1.5168 | filter or cover plate |
| 34 | infinity | 4 | air |  |
| 35 | infinity | 3 | 1.50847 | filter or cover plate |
| 36 | infinity | d36 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.5 | mm | 0.094 | printed | Example 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.526 | mm | 0.03 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 21.8 | mm | 0.0872 | printed | Example 9 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.526 | mm | 0.03 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 20.1 | mm | 0.0804 | printed | Example 9 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.526 | mm | 0.03 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
