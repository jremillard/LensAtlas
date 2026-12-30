# Zoom lens, 17 elements, 9.1 to 35.999 mm, f/2.04 to 2.567

- lens: US6414799B1/example-4
- source: US6414799B1
- example: Example 4 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.1 to 35.999
- f_number: 2.04 to 2.567
- half_field_deg: 34.2 to 9.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens, and image pickup device using
the same". It has 17 elements and 2 aspheric surfaces. The focal length is 9.1 to 35.999 mm at
f/2.04 to 2.567, with a half field of 34.2 to 9.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d19 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.1 | 2.04 | 34.2 | 1 | 28.955 | 12.997 | 5.987 | 1.5 | 1.29 |
| 2 | 18.099 | 2.169 | 17.7 | 17.41 | 12.545 | 9.06 | 7.331 | 4.093 | 1.29 |
| 3 | 35.999 | 2.567 | 9.2 | 28.125 | 1.83 | 1.5 | 11.164 | 7.821 | 1.29 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.8822 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 43.0184 | 7.7167 | 1.618 / 63.33 | element 2 |
| 3 | 215.4918 | 0.15 | air |  |
| 4 | 56.6744 | 5.2608 | 1.788 / 47.37 | element 3 |
| 5 | 210.6354 | d5 | air |  |
| 6 | 115.8384 | 1.9 | 1.7725 / 49.6 | element 4 |
| 7 | 13.4369 | 6.6384 | air |  |
| 8 | -184.0079 | 1.4 | 1.84666 / 23.78 | element 5 |
| 9 | 51.9993 | 3.0871 | air |  |
| 10 | -70.1095 | 1.3 | 1.48749 / 70.21 | element 6 |
| 11 | 20.8898 | 4.1 | 1.80518 / 25.42 | element 7 |
| 12 | -225.1451 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 282.5453 | 3.7429 | 1.84666 / 23.78 | element 8 |
| 15 | -130.6731 | 3.2521 | air |  |
| 16 | 14.8931 | 3.4036 | 1.6935 / 53.2 | element 9, asphere |
| 17 | 55.3558 | 0.15 | air |  |
| 18 | 31.8221 | 0.9821 | 1.53172 / 48.84 | element 10 |
| 19 | 12.5428 | d19 | air |  |
| 20 | -37.2538 | 1.1 | 1.80518 / 25.42 | element 11 |
| 21 | 22.6199 | 3.6567 | 1.618 / 63.33 | element 12 |
| 22 | -51.918 | 0.15 | air |  |
| 23 | 58.125 | 3.1659 | 1.618 / 63.33 | element 13 |
| 24 | -47.9539 | 0.15 | air |  |
| 25 | 49.816 | 3.085 | 1.6935 / 53.22 | element 14 |
| 26 | -68.4373 | d26 | air | asphere |
| 27 | infinity | 24 | 1.51633 / 64.14 | element 15 |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 1.57 | 1.54771 / 62.84 | element 16 |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 0.8 | 1.523 / 55 | element 17 |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.3206E-05 | -3.4393E-08 | -8.8948E-11 | -1.139E-12 |
| 26 | 0 | 5.9803E-06 | -1.6502E-08 | 1.1359E-10 | -8.3588E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1 | mm | 0.0364 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.29 | mm | 0.02 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 18.099 | mm | 0.0724 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.29 | mm | 0.02 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 35.999 | mm | 0.144 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1.29 | mm | 0.02 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- US6646814B2 prints the same example; the two texts were compared digit by digit.
- The patent prints L = 1.290 for the distance from the last surface to the image; the table gives
  this at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
