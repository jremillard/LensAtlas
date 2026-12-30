# Zoom lens, 11 elements, 4.5 to 45 mm, f/1.83 to 2.81

- lens: US6191894B1/example-1
- source: US6191894B1
- example: Tables 1 to 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 45
- f_number: 1.83 to 2.81
- half_field_deg: 27 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sharp Kabushiki Kaisha from the patent "Zoom lens and imaging device incorporating
the same". It has 11 elements and 5 aspheric surfaces. The focal length is 4.5 to 45 mm at f/1.83 to
2.81, with a half field of 27 to 2.9 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 1.83 | 27 | 0.39 | 9.18 | 1.84 | 0.6 | 1.141012 |
| 2 | 26 | 2.33 | 5 | 7.53 | 2.04 | 0.47 | 1.97 | 1.113322 |
| 3 | 45 | 2.81 | 2.9 | 9.18 | 0.39 | 1.76 | 0.67 | 1.176462 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.342 | 0.5 | 1.92288 / 20.9 | element 1 |
| 2 | 13.784 | 3.84 | 1.691 / 54.7 | element 2 |
| 3 | -161.103 | 0.1 | air |  |
| 4 | 12.719 | 2.29 | 1.6228 / 56.9 | element 3 |
| 5 | 31.46 | d5 | air |  |
| 6 | 48.735 | 0.5 | 1.81474 / 37 | element 4, asphere |
| 7 | 6.382 | 1.08 | air | asphere |
| 8 | -5.1 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 4.097 | 1.27 | 1.92286 / 20.9 | element 6 |
| 10 | 39.415 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 6.498 | 2.14 | 1.58913 / 61.3 | element 7, asphere |
| 13 | -17.508 | d13 | air |  |
| 14 | 5.101 | 0.5 | 1.84666 / 23.8 | element 8 |
| 15 | 3.222 | 2.2 | 1.58313 / 59.5 | element 9 |
| 16 | -12.478 | d16 | air | asphere |
| 17 | 9.929 | 0.5 | 1.8061 / 33.3 | element 10 |
| 18 | 2.506 | 2.14 | air |  |
| 19 | infinity | 1.6 | 1.5168 / 64.2 | infrared cut filter |
| 20 | infinity | 0.38 | air |  |
| 21 | 18.963 | 1.85 | 1.60578 / 44 | element 11 |
| 22 | -6.142 | 0.1 | air | asphere |
| 23 | infinity | 2.25 | 1.5168 / 64.2 | low-pass filter and cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.88E-03 | -5.35E-04 | 5.45E-05 | -1.55E-06 |
| 7 | 0 | 5.41E-03 | -3.79E-04 | 1.04E-05 | 7.62E-06 |
| 12 | 0 | -1.02445E-03 | -3.02335E-06 | -9.48623E-08 | -1.90932E-09 |
| 16 | 0 | 2.13727E-03 | -1.05519E-04 | -1.20839E-06 | 1.81422E-07 |
| 22 | 0 | -2.27068E-03 | 2.86986E-04 | -4.40551E-05 | 2.24236E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | Tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | Tables 1 to 3 in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | Tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
