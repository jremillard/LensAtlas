# Zoom lens, 8 elements, 5.6 to 14.75 mm, f/2.8 to 5.4

- lens: US6268964B1/embodiment-3
- source: US6268964B1
- example: Embodiment 3, tables 5 and 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 5.6 to 14.75
- f_number: 2.8 to 5.4
- half_field_deg: 34.3 to 13.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Step zoom lens". It has 8
elements and 2 aspheric surfaces. The focal length is 5.6 to 14.75 mm at f/2.8 to 5.4, with a half
field of 34.3 to 13.8 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.8 | 34.3 | 11.379 | 10.246 | 0.2 | 2.57989e-05 |
| 2 | 6.62 | 3 | 29.5 | 8.038 | 9.218 | 1.228 | 0.0003696243 |
| 3 | 7.64 | 3.2 | 25.9 | 5.862 | 8.19 | 2.255 | 0.001136597 |
| 4 | 8.65 | 3.4 | 23 | 4.439 | 7.163 | 3.282 | 0.001465083 |
| 5 | 10.69 | 3.9 | 18.8 | 2.991 | 5.108 | 5.338 | 0.001050018 |
| 6 | 14.75 | 5.4 | 13.8 | 2.991 | 0.998 | 9.448 | 0.002332709 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.356 | 1.3 | 1.6691 / 55.4 | element 1, asphere |
| 2 | 6.25 | 4.622 | air |  |
| 3 | -70.102 | 1.1 | 1.72 / 50.2 | element 2 |
| 4 | 12.351 | 1.328 | air |  |
| 5 | 11.946 | 2.2 | 1.80518 / 25.4 | element 3 |
| 6 | 34.386 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 8.937 | 2.341 | 1.58913 / 61.2 | element 4 |
| 9 | 109.84 | 0.582 | air |  |
| 10 | 9.247 | 3 | 1.48749 / 70.2 | element 5 |
| 11 | -26.849 | 1.2 | 1.80518 / 25.4 | element 6 |
| 12 | 14.316 | 1.635 | air |  |
| 13 | 19.132 | 2 | 1.6691 / 55.4 | element 7, asphere |
| 14 | 62.488 | d14 | air |  |
| 15 | 15.87 | 2.5 | 1.74077 / 27.8 | element 8 |
| 16 | 16.617 | 4.001 | air |  |
| 17 | infinity | 5 | 1.51633 / 64.1 | filters as one block |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 6.085E-05 | 4.954E-07 | 9.721E-09 |
| 13 | 0 | -7.024E-04 | -8.844E-06 | -3.487E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.0224 | printed | Embodiment 3, tables 5 and 6, in text.md |
| f_2 | focal length | position 2 | 6.62 | mm | 0.0265 | printed | Embodiment 3, tables 5 and 6, in text.md |
| f_3 | focal length | position 3 | 7.64 | mm | 0.0306 | printed | Embodiment 3, tables 5 and 6, in text.md |
| f_4 | focal length | position 4 | 8.65 | mm | 0.0346 | printed | Embodiment 3, tables 5 and 6, in text.md |
| f_5 | focal length | position 5 | 10.69 | mm | 0.0428 | printed | Embodiment 3, tables 5 and 6, in text.md |
| f_6 | focal length | position 6 | 14.75 | mm | 0.059 | printed | Embodiment 3, tables 5 and 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
