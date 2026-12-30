# Zoom lens, 8 elements, 29.02 to 101.537 mm, f/5.79 to 13

- lens: US6570716B2/example-2
- source: US6570716B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.02 to 101.537
- f_number: 5.79 to 13
- half_field_deg: 36.75 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera comprising
the same". It has 8 elements and 3 aspheric surfaces. The focal length is 29.02 to 101.537 mm at
f/5.79 to 13, with a half field of 36.75 to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 29.02 | 5.79 | 36.75 | 13.16 | 6.81 |
| 2 | 54.567 | 8.5 | 21.855 | 5.6 | 32.12 |
| 3 | 101.537 | 13 | 12.1 | 1.63 | 78.66 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.894 | 1.5 | 1.804 / 46.57 | element 1 |
| 2 | 9.602 | 4.59 | 1.70154 / 41.24 | element 2 |
| 3 | -140.027 | 0.2 | air |  |
| 4 | 15.781 | 1.3 | 1.69895 / 30.13 | element 3 |
| 5 | 10.298 | 3.87 | 1.48749 / 70.23 | element 4 |
| 6 | -118.734 | 1.62 | air |  |
| 7 | 25.046 | 3.31 | 1.58313 / 59.46 | element 5, asphere |
| 8 | -22.365 | 1 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -65.208 | 1.8 | 1.52542 / 55.78 | element 6, asphere |
| 11 | -72.294 | 0.6 | air |  |
| 12 | -72.294 | 2.7 | 1.64769 / 33.79 | element 7 |
| 13 | -27.718 | 3.8 | air |  |
| 14 | -10.612 | 1.52 | 1.741 / 52.64 | element 8 |
| 15 | -104.259 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.33247E-05 | 8.59472E-07 | -7.19877E-10 | 2.18915E-11 |
| 8 | 0 | 3.68786E-05 | 1.03343E-06 | -1.38753E-08 | 2.41611E-10 |
| 10 | 25.751 | 6.86747E-05 | 1.28731E-07 | 1.71962E-09 | 3.38838E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.02 | mm | 0.116 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.81 | mm | 0.17412 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 54.567 | mm | 0.218 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.12 | mm | 0.327402 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 101.537 | mm | 0.406 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 78.66 | mm | 0.609222 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives "12 9.602" for the radius of surface 2 and no minus sign for A4 of surface 7. The
  same lens in US6906869B2 has 9.602 and -1.33247E-5, and these fit: the focal lengths and image
  distances follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
