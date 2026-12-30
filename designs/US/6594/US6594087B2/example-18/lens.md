# Zoom lens, 19 elements, 7.27244 to 74.70039 mm, f/2.8 to 3.5

- lens: US6594087B2/example-18
- source: US6594087B2
- example: Example 18 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.27244 to 74.70039
- f_number: 2.8 to 3.5
- half_field_deg: 38.45 to 4.09
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 19 elements and 4
aspheric surfaces. The focal length is 7.27244 to 74.70039 mm at f/2.8 to 3.5, with a half field of
38.45 to 4.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d22 | d25 | d30 | d37 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.27244 | 2.8 | 38.45 | 1.36006 | 52.28998 | 17.27794 | 1.5 | 6.18489 | 2.397 | -1.28802e-05 |
| 2 | 23.30032 | 3.5 | 13.05 | 31.15403 | 11.32834 | 8.92919 | 6.44912 | 5.46432 | 6.509 | -0.0002951947 |
| 3 | 74.70039 | 3.5 | 4.09 | 59.61613 | 1.70314 | 1.02608 | 16.47111 | 6.07561 | 3.827 | 0.0002170942 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.6717 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 61.4682 | 0.1 | air |  |
| 3 | 61.7093 | 7.75 | 1.497 / 81.54 | element 2 |
| 4 | 391.3879 | 0.2 | air |  |
| 5 | 71.812 | 5.85 | 1.60311 / 60.64 | element 3 |
| 6 | 318.2499 | d6 | air |  |
| 7 | 360.3572 | 1.8 | 1.816 / 46.62 | element 4 |
| 8 | 18.877 | 5.9565 | air |  |
| 9 | -91.8447 | 1.1 | 1.734 / 51.47 | element 5 |
| 10 | 33.5783 | 5.2551 | air |  |
| 11 | -31.3548 | 1.2 | 1.713 / 53.87 | element 6, asphere |
| 12 | 48050 | 0.15 | air |  |
| 13 | 97.584 | 6.2516 | 1.69895 / 30.13 | element 7 |
| 14 | -27.8035 | d14 | air |  |
| 15 | -275.066 | 1.8 | 1.78472 / 25.68 | element 8 |
| 16 | 268.7641 | 1 | air | asphere |
| 17 | infinity | d17 | air | stop |
| 18 | 18.6304 | 5.6253 | 1.497 / 81.54 | element 9, asphere |
| 19 | -57.6238 | 0.1774 | air |  |
| 20 | 34.9774 | 1.141 | 1.8044 / 39.59 | element 10 |
| 21 | 14.9385 | 4.3 | 1.497 / 81.54 | element 11 |
| 22 | 4295.3319 | d22 | air |  |
| 23 | -226.383 | 0.9 | 1.51633 / 64.14 | element 12 |
| 24 | 11.9132 | 3.6481 | 1.84666 / 23.78 | element 13 |
| 25 | 15.2759 | d25 | air |  |
| 26 | 54.3162 | 3.313 | 1.497 / 81.54 | element 14 |
| 27 | -51.5747 | 0.15 | air | asphere |
| 28 | 49.4131 | 5.2625 | 1.60311 / 60.64 | element 15 |
| 29 | -13.1129 | 0.85 | 1.84666 / 23.78 | element 16 |
| 30 | -36.5139 | d30 | air |  |
| 31 | infinity | 16 | 1.51633 / 64.14 | element 17 |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 2.6 | 1.54771 / 62.84 | element 18 |
| 34 | infinity | 1 | air |  |
| 35 | infinity | 0.75 | 1.51633 / 64.14 | element 19 |
| 36 | infinity | 1.24 | air |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 3.54E-06 | -7.6377E-09 | 4.0209E-11 |
| 16 | 0 | -4.0343E-07 | 2.7672E-08 | -2.538E-10 |
| 18 | 0 | -2.6388E-05 | -1.7329E-09 | -1.6305E-10 |
| 27 | 0 | -3.4938E-06 | -5.9935E-09 | -2.8356E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.27244 | mm | 0.0291 | printed | Example 18 in text.md |
| f_2 | focal length | position 2 | 23.30032 | mm | 0.0932 | printed | Example 18 in text.md |
| f_3 | focal length | position 3 | 74.70039 | mm | 0.299 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints surface 15 as flat. Then no printed focal length follows. The radius -275.066 mm
  is calculated: with this one number all three focal lengths and all three image positions follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
