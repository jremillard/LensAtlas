# Zoom lens, 17 elements, 9.2 to 35.5 mm, f/2.007 to 2.328

- lens: US6414799B1/example-1
- source: US6414799B1
- example: Example 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.2 to 35.5
- f_number: 2.007 to 2.328
- half_field_deg: 34 to 9.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens, and image pickup device using
the same". It has 17 elements and 2 aspheric surfaces. The focal length is 9.2 to 35.5 mm at f/2.007
to 2.328, with a half field of 34 to 9.4 degrees. The table gives 3 positions.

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
| 1 | 9.2 | 2.007 | 34 | 1 | 31.555 | 9.475 | 6.748 | 1.7 | 1.29 |
| 2 | 18.2 | 2.176 | 18.1 | 15.911 | 16.623 | 4.871 | 8.658 | 4.403 | 1.29 |
| 3 | 35.5 | 2.328 | 9.4 | 27.466 | 5.088 | 1.5 | 9.436 | 6.997 | 1.29 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.3229 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 46.9479 | 7.2222 | 1.618 / 63.33 | element 2 |
| 3 | 213.1431 | 0.15 | air |  |
| 4 | 43.5892 | 5.7376 | 1.7725 / 49.6 | element 3 |
| 5 | 120.8546 | d5 | air |  |
| 6 | 65.425 | 1.8 | 1.7725 / 49.6 | element 4 |
| 7 | 12.7426 | 7.2504 | air |  |
| 8 | 518.2953 | 1.5 | 1.84666 / 23.78 | element 5 |
| 9 | 73.8369 | 2.2847 | air |  |
| 10 | -50.7599 | 1.4 | 1.48749 / 70.23 | element 6 |
| 11 | 18.2832 | 4.0189 | 1.80518 / 25.42 | element 7 |
| 12 | 106.5482 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 34.7436 | 2.9677 | 1.84666 / 23.78 | element 8 |
| 15 | -53.559 | 0.1 | air |  |
| 16 | 30.9459 | 3.0469 | 1.6935 / 53.22 | element 9, asphere |
| 17 | -46.126 | 0.218 | air |  |
| 18 | -38.1348 | 1 | 1.80518 / 25.42 | element 10 |
| 19 | 20.7424 | d19 | air |  |
| 20 | -13.5 | 1.294 | 1.80518 / 25.42 | element 11 |
| 21 | -246.7759 | 3.8309 | 1.618 / 63.33 | element 12 |
| 22 | -20.3394 | 0.1303 | air |  |
| 23 | 61.8595 | 4.9657 | 1.618 / 63.33 | element 13 |
| 24 | -26.9518 | 0.6609 | air |  |
| 25 | 248.9494 | 2.7894 | 1.6935 / 53.22 | element 14 |
| 26 | -39.8402 | d26 | air | asphere |
| 27 | infinity | 24 | 1.51633 / 64.14 | element 15 |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 1.57 | 1.54771 / 62.84 | element 16 |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 0.8 | 1.523 / 55 | element 17 |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -8.0364E-06 | 8.1241E-08 | -1.9286E-09 | 1.7517E-11 |
| 26 | 0 | 1.4849E-05 | 1.6305E-08 | -8.0908E-11 | 1.6693E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.2 | mm | 0.0368 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.29 | mm | 0.02 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 18.2 | mm | 0.0728 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.29 | mm | 0.02 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 35.5 | mm | 0.142 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1.29 | mm | 0.02 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- US6646814B2 prints the same example; the two texts were compared digit by digit.
- The patent prints L = 1.290 for the distance from the last surface to the image; the table gives
  this at all three positions.
- The text of this patent prints d8 = "inf" and loses the minus signs of A4 and A8. US6646814B2
  prints d8 = 1.5000 and the signs; only with these the focal lengths and the sharpness at full
  aperture follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
