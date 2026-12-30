# Night vision lens, 10 elements, 100 mm, f/1.15

- lens: US4329024A/table-2
- source: US4329024A
- example: (19), the 2. lens table in text.md
- type: night vision lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.15
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens for night vision equipment by Pilkington. A large front group of four elements
stands far in front of a small rear group with a prism that can mix in the light of a display, and
it images on the photocathode of an image tube. The rear element flattens the field. The focal
length is 100 mm at f/1.15, with a half field of 4.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.94 | 6.31 | 1.55232 / 63.46 | element 1 |
| 2 | 719.231 | 0.311 | air |  |
| 3 | 127.061 | 16.438 | 1.55232 / 63.46 | element 2 |
| 4 | -180.841 | 3.552 | 1.64793 / 33.8 | element 3 |
| 5 | 366.169 | 0.311 | air |  |
| 6 | 94.114 | 14.041 | 1.53996 / 59.71 | element 4 |
| 7 | -202.526 | 3.552 | 1.55115 / 49.68 | element 5 |
| 8 | 112.544 | 89.439 | air |  |
| 9 | 31.501 | 6.154 | 1.55671 / 58.65 | element 6 |
| 10 | -81.708 | 2.211 | 1.69895 / 30.07 | element 7 |
| 11 | -193.701 | 0.76 | air |  |
| 12 | infinity | 1.14 | air | stop |
| 13 | infinity | 1.863 | 1.54739 / 53.63 | element 8 |
| 14 | infinity | 19.457 | 1.69895 / 30.07 | element 9 |
| 15 | infinity | 1.261 | air |  |
| 16 | -66.749 | 1.894 | 1.69895 / 30.07 | element 10 |
| 17 | 56.803 | 4.816 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | (19), the 2. lens table in text.md |
| bf | paraxial focus from the last surface |  | 4.816 | mm | 0.6 | printed | (19), the 2. lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with a plane surface are the window and the prism that mixes in the picture of a display.
- The stop is given in the text as a distance behind surface R11. It has a row of its own here, so
  the surface numbers behind it are one higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
