# Zoom lens, 16 elements, 7.15436 to 50.05002 mm, f/2.0482 to 2.5012

- lens: US6594087B2/example-19
- source: US6594087B2
- example: Example 19 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.15436 to 50.05002
- f_number: 2.0482 to 2.5012
- half_field_deg: 38.38 to 6.16
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements and 3
aspheric surfaces. The focal length is 7.15436 to 50.05002 mm at f/2.0482 to 2.5012, with a half
field of 38.38 to 6.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d19 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.15436 | 2.0482 | 38.38 | 1.375 | 53.62605 | 23.19509 | 7.0058 | 1.19821 | -0.0002741087 |
| 2 | 18.83672 | 2.3536 | 15.78 | 23.10024 | 19.09389 | 10.31787 | 12.70882 | 7.5545 | 0.0007942965 |
| 3 | 50.05002 | 2.5012 | 6.16 | 44.56543 | 6.13762 | 3.56923 | 18.49477 | 9.33878 | 0.003131536 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.8951 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 61.5389 | 11 | 1.497 / 81.54 | element 2 |
| 3 | -641.2805 | 0.275 | air |  |
| 4 | 51.418 | 6.1875 | 1.6968 / 55.53 | element 3 |
| 5 | 146.6226 | d5 | air |  |
| 6 | 148.722 | 1.901 | 1.834 / 37.16 | element 4 |
| 7 | 15.196 | 8.25 | air |  |
| 8 | -17.1556 | 1.65 | 1.8061 / 40.92 | element 5 |
| 9 | 15.0399 | 2.0625 | air | asphere |
| 10 | 58.8129 | 3.4375 | 1.68893 / 31.07 | element 6 |
| 11 | -74.315 | 0.2062 | air |  |
| 12 | 241.0544 | 4.8125 | 1.68893 / 31.07 | element 7 |
| 13 | -21.383 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 37.4279 | 3.4375 | 1.497 / 81.54 | element 8, asphere |
| 16 | -462.8778 | 0.2062 | air |  |
| 17 | 15.8702 | 5.5 | 1.59551 / 39.24 | element 9 |
| 18 | 79.4628 | 1.375 | 1.8061 / 40.92 | element 10 |
| 19 | 14.4884 | d19 | air |  |
| 20 | 26.6553 | 4.125 | 1.834 / 37.16 | element 11 |
| 21 | 147.2888 | 0.4125 | air |  |
| 22 | 142.7176 | 1.375 | 1.84666 / 23.78 | element 12 |
| 23 | 17.8989 | 6.1875 | 1.497 / 81.54 | element 13 |
| 24 | -22.9886 | d24 | air | asphere |
| 25 | infinity | 23.375 | 1.51633 / 64.14 | element 14 |
| 26 | infinity | 1.375 | air |  |
| 27 | infinity | 2.2 | 1.54771 / 62.84 | element 15 |
| 28 | infinity | 1.375 | air |  |
| 29 | infinity | 1.0313 | 1.523 / 55 | element 16 |
| 30 | infinity | 3.2468 | air |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.4335E-04 | 3.6008E-07 | -1.5707E-09 | 0 |
| 15 | 0 | -8.3514E-06 | -6.4776E-10 | -1.3217E-11 | 0 |
| 24 | 0 | 2.1082E-05 | 9.2526E-08 | -1.4509E-09 | 6.86E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.15436 | mm | 0.0286 | printed | Example 19 in text.md |
| f_2 | focal length | position 2 | 18.83672 | mm | 0.0753 | printed | Example 19 in text.md |
| f_3 | focal length | position 3 | 50.05002 | mm | 0.2 | printed | Example 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the label A8 twice for surface 15: -6.4776 x 10^-10 and -1.3217 x 10^-11. The
  first one is A6; with it the image on the axis is sharper at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
