# Zoom lens, 11 elements, 28.8 to 101.9 mm, f/4.6 to 8

- lens: US5640276A/example-4
- source: US5640276A
- example: Example 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.9
- f_number: 4.6 to 8
- half_field_deg: 36.87 to 11.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Four-unit zoom lens system having a high
zoom ratio". It has 11 elements and 1 aspheric surface. The focal length is 28.8 to 101.9 mm at
f/4.6 to 8, with a half field of 36.87 to 11.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | 36.87 | 3.7 | 13.819 | 4.6 | 4.5 |
| 2 | 54.2 | 6.1 | 21.73 | 14.355 | 6.497 | 4.584 | 23.7 |
| 3 | 101.9 | 8 | 11.97 | 28.202 | 1.3 | 5.032 | 50.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -104.875 | 2 | 1.834 / 37.16 | element 1 |
| 2 | 37.289 | 5 | 1.51742 / 52.41 | element 2 |
| 3 | -81.218 | 0.2 | air |  |
| 4 | 36.476 | 4.5 | 1.58904 / 53.2 | element 3 |
| 5 | -143.16 | d5 | air |  |
| 6 | -30.721 | 1 | 1.7725 / 49.66 | element 4 |
| 7 | 12.824 | 0.79 | air |  |
| 8 | 17.361 | 3 | 1.78472 / 25.68 | element 5 |
| 9 | -92.818 | 1.5 | air |  |
| 10 | infinity | 2.5 | air | stop |
| 11 | 41.299 | 3.88 | 1.51633 / 64.15 | element 6 |
| 12 | -24.718 | 0.75 | air | asphere |
| 13 | -30.967 | 1.2 | 1.80518 / 25.43 | element 7 |
| 14 | 21.69 | 5.2 | 1.6968 / 55.52 | element 8 |
| 15 | -14.215 | d15 | air |  |
| 16 | -52.404 | 3.5 | 1.78472 / 25.68 | element 9 |
| 17 | -19.536 | 1.25 | air |  |
| 18 | -20.076 | 1.6 | 1.7725 / 49.66 | element 10 |
| 19 | -393.642 | d19 | air |  |
| 20 | -18.326 | 2.2 | 1.72916 / 54.68 | element 11 |
| 21 | -140.087 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 7.7132E-05 | 3.3027E-07 | -2.4906E-09 | 3.8477E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.5 | mm | 0.1728 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 54.2 | mm | 0.217 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.7 | mm | 0.3252 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.4 | mm | 0.6114 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent text prints radius 17 as 19.5360 without its minus sign. With -19.5360 all three focal
  lengths and back focal distances follow.
- The patent prints P = 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
