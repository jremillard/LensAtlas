# Zoom lens, 12 elements, 4.5 to 45 mm, f/1.84 to 2.7

- lens: US6191894B1/example-3
- source: US6191894B1
- example: Tables 7 to 9 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 45
- f_number: 1.84 to 2.7
- half_field_deg: 27 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sharp Kabushiki Kaisha from the patent "Zoom lens and imaging device incorporating
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.5 to 45 mm at f/1.84 to
2.7, with a half field of 27 to 2.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d18 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 1.84 | 27 | 0.39 | 8.67 | 1.96 | 0.59 | 1.200924 |
| 2 | 26 | 2.33 | 5 | 7.12 | 1.94 | 0.47 | 2.08 | 1.167478 |
| 3 | 45 | 2.7 | 2.9 | 8.65 | 0.41 | 1.89 | 0.66 | 1.146659 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.926 | 0.5 | 1.84666 / 23.8 | element 1 |
| 2 | 12.577 | 4 | 1.757 / 47.7 | element 2 |
| 3 | -334.526 | 0.1 | air |  |
| 4 | 11.644 | 2.54 | 1.497 / 81.6 | element 3 |
| 5 | 32.791 | d5 | air |  |
| 6 | 31.903 | 0.5 | 1.81474 / 37 | element 4, asphere |
| 7 | 7.494 | 1.47 | air |  |
| 8 | -5.462 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 3.558 | 1.27 | 1.92286 / 20.9 | element 6 |
| 10 | 13.04 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 4.668 | 2.55 | 1.5168 / 64.2 | element 7, asphere |
| 13 | -14.653 | 0.1 | air |  |
| 14 | -35.174 | 0.5 | 1.82027 / 29.7 | element 8 |
| 15 | -57.035 | d15 | air | asphere |
| 16 | 4.325 | 0.5 | 1.69894 / 30.1 | element 9 |
| 17 | 2.466 | 1.7 | 1.58313 / 59.5 | element 10 |
| 18 | -61.377 | d18 | air | asphere |
| 19 | -14.24 | 0.5 | 1.8061 / 33.3 | element 11 |
| 20 | 3.772 | 0.48 | air |  |
| 21 | infinity | 1.6 | 1.5168 / 64.2 | infrared cut filter |
| 22 | infinity | 1.06 | air |  |
| 23 | 5.84 | 1.9 | 1.6398 / 34.6 | element 12 |
| 24 | -12.696 | 0.1 | air |  |
| 25 | infinity | 2.25 | 1.5168 / 64.2 | low-pass filter and cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.54268E-04 | 2.93899E-05 | -7.03576E-07 | 1.38848E-07 |
| 12 | 0 | -1.10746E-03 | 6.82738E-05 | -6.98061E-06 | 2.41862E-07 |
| 15 | 0 | 1.3073E-04 | 1.77048E-04 | -1.84182E-05 | 1.01094E-06 |
| 18 | 0 | 2.56301E-03 | -3.43509E-04 | 7.26583E-05 | -6.44093E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | Tables 7 to 9 in text.md |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | Tables 7 to 9 in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | Tables 7 to 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
