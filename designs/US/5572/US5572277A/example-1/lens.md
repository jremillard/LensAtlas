# Zoom lens, 14 elements, 4 to 38.8 mm, f/1.8 to 2.79

- lens: US5572277A/example-1
- source: US5572277A
- example: Example 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 38.8
- f_number: 1.8 to 2.79
- half_field_deg: 38.2 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 14 elements and 2
aspheric surfaces. The focal length is 4 to 38.8 mm at f/1.8 to 2.79, with a half field of 38.2 to
4.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 1.8 | 38.2 | 0.8 | 12.562 | 6.712 | 0.801 | 1.357 | 1.27 |
| 2 | 14.14 | 2.42 | 12.6 | 16.143 | 5.414 | 3.282 | 2.203 | 3.385 | 1.27 |
| 3 | 38.8 | 2.79 | 4.6 | 25.223 | 1.86 | 1.852 | 5.889 | 1.13 | 1.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.7998 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 25.2433 | 5.563 | 1.60311 / 60.7 | element 2 |
| 3 | 129.0188 | 0.15 | air |  |
| 4 | 28.5316 | 3.5166 | 1.60311 / 60.7 | element 3 |
| 5 | 90.8401 | d5 | air |  |
| 6 | 71.8525 | 0.8 | 1.6968 / 55.52 | element 4 |
| 7 | 6.1802 | 4.0886 | air |  |
| 8 | -65.4944 | 0.8 | 1.48749 / 70.2 | element 5 |
| 9 | 6.1694 | 2.2396 | 1.80518 / 25.43 | element 6 |
| 10 | 9.6531 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 8.5843 | 2.8787 | 1.66524 / 55.1 | element 7, asphere |
| 13 | -698.1691 | 0.5 | air |  |
| 14 | 11.0026 | 1 | 1.84666 / 23.78 | element 8 |
| 15 | 5.3377 | 4.5348 | 1.48749 / 70.2 | element 9 |
| 16 | -19.2158 | d16 | air |  |
| 17 | 19.4525 | 1.5 | 1.48749 / 70.2 | element 10, asphere |
| 18 | 16.8369 | d18 | air |  |
| 19 | infinity | 0.77 | 1.54771 / 62.83 | element 11 |
| 20 | infinity | 1.6 | 1.5242 / 70.2 | element 12 |
| 21 | infinity | 1.86 | 1.54771 / 62.83 | element 13 |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 0.75 | 1.48749 / 70.2 | element 14 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.672E-04 | -1.4393E-06 | 0 |
| 17 | 0 | -6.6806E-04 | -4.1146E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.016 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.27 | mm | 0.024 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 14.14 | mm | 0.0566 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.27 | mm | 0.08484 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 38.8 | mm | 0.155 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.27 | mm | 0.2328 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent text prints radius 1 as 58.7998. With 38.7998, one digit changed, the three focal
  lengths follow to 0.02 % and the image stays 1.27 mm behind the last surface at all three
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
