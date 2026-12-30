# Zoom lens, 11 elements, 9.54 to 27.99 mm, f/2.07 to 2.99

- lens: US6661458B1/example-1
- source: US6661458B1
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.54 to 27.99
- f_number: 2.07 to 2.99
- half_field_deg: 29.865 to 11.38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Image pickup apparatus and image pickup
apparatus system". It has 11 elements and 2 aspheric surfaces. The focal length is 9.54 to 27.99 mm
at f/2.07 to 2.99, with a half field of 29.865 to 11.38 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d17 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.54 | 2.07 | 29.865 | 1.0365 | 18.4313 | 4.598 | 1.5381 | 12.2409 | 0.9976133 |
| 2 | 16.81 | 2.5 | 18.235 | 9.5551 | 10.0496 | 2.8515 | 2.1864 | 14.5442 | 0.9972018 |
| 3 | 27.99 | 2.99 | 11.38 | 16.3421 | 5.2305 | 0.9711 | 2.3168 | 15.8056 | 0.9925335 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.6051 | 2 | 1.72825 / 28.46 | element 1 |
| 2 | 29.5202 | 2.474 | air |  |
| 3 | 30.6986 | 7.9296 | 1.48749 / 70.23 | element 2 |
| 4 | -151.2076 | 0.3 | air |  |
| 5 | 23.0776 | 4.2147 | 1.48749 / 70.23 | element 3 |
| 6 | 53.5565 | d6 | air |  |
| 7 | 122.9534 | 1.2 | 1.741 / 52.64 | element 4, asphere |
| 8 | 9.2118 | 7.0697 | air |  |
| 9 | -16.2954 | 1.1 | 1.62299 / 58.16 | element 5 |
| 10 | 72.0218 | 0.15 | air |  |
| 11 | 35.5144 | 2.5944 | 1.84666 / 23.78 | element 6 |
| 12 | -65.9904 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 12.3071 | 2.7945 | 1.48749 / 70.23 | element 7, asphere |
| 15 | -1098.3117 | 8.4624 | air |  |
| 16 | 35.9276 | 0.8 | 1.76182 / 26.52 | element 8 |
| 17 | 12.6255 | d17 | air |  |
| 18 | 51.4623 | 2.1957 | 1.48749 / 70.23 | element 9 |
| 19 | -29.7927 | 0.15 | air |  |
| 20 | 15.1018 | 3.6681 | 1.7725 / 49.6 | element 10 |
| 21 | -49.8781 | 2.9257 | 1.84666 / 23.78 | element 11 |
| 22 | 64.2107 | d22 | air |  |
| 23 | infinity | 0.3888 | 1.51633 / 64.14 | plate |
| 24 | infinity | 0.8748 | 1.54771 / 62.84 | plate |
| 25 | infinity | 0.3888 | air |  |
| 26 | infinity | 0.3645 | 1.51633 / 64.14 | plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 3.72514E-05 | -1.2301E-07 | 1.00234E-10 | -5.04667E-14 |
| 14 | -0.55584 | -2.90823E-05 | 2.06079E-07 | -3.83163E-09 | 1.7196E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.54 | mm | 0.0382 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 16.81 | mm | 0.0672 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 27.99 | mm | 0.112 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
