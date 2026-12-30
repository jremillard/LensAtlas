# Zoom lens, 12 elements, 33 to 43 mm, f/2.92 to 3

- lens: US6785055B2/example-8
- source: US6785055B2
- example: Example 8 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33 to 43
- f_number: 2.92 to 3
- half_field_deg: 14.95 to 19.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 33 to 43 mm at f/2.92 to 3, with a half field of 14.95 to
19.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d15 | d21 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 43 | 2.92 | 14.95 | 13 | 5 | 25 | 19.1 | 12.5 | 0.538 |
| 2 | 38 | 2.96 | 16.85 | 13.493 | 14.338 | 15.168 | 24.6 | 7 | 0.538 |
| 3 | 33 | 3 | 19.2 | 17.44 | 20.577 | 4.983 | 30.1 | 1.5 | 0.538 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.752 | 4 | 1.5251 | element 1, asphere |
| 2 | 31.565 | 5.8 | air |  |
| 3 | 110.847 | 2.3 | 1.48749 | element 2 |
| 4 | 31.316 | d4 | air |  |
| 5 | -39.478 | 1.8 | 1.71736 | element 3 |
| 6 | 163.977 | 1.8 | air |  |
| 7 | 153.34 | 7.5 | 1.7725 | element 4 |
| 8 | -44.714 | d8 | air |  |
| 9 | 62.107 | 5.2 | 1.805 | element 5 |
| 10 | -931.541 | d10 | air |  |
| 11 | 66.136 | 1.4 | 1.62041 | element 6 |
| 12 | 22.13 | 2.1 | air |  |
| 13 | 23.718 | 2.8 | 1.80518 | element 7, asphere |
| 14 | 33.672 | 2.2 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -105.66 | 6.7 | 1.497 | element 8 |
| 17 | -28.799 | 1.2 | air |  |
| 18 | -30.626 | 1.9 | 1.71736 | element 9 |
| 19 | 166.242 | 3 | air |  |
| 20 | -212.494 | 7 | 1.497 | element 10 |
| 21 | -37.942 | d21 | air |  |
| 22 | 151.852 | 6 | 1.497 | element 11 |
| 23 | -65.922 | 0.2 | air |  |
| 24 | 58.021 | 5 | 1.497 | element 12 |
| 25 | 817.027 | 25.7 | air |  |
| 26 | infinity | 32.5 | 1.5168 | filter or cover plate |
| 27 | infinity | 4 | air |  |
| 28 | infinity | 3 | 1.50847 | filter or cover plate |
| 29 | infinity | d29 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1 | 2.4917E-06 | 2.0214E-10 | 1.0558E-12 |
| 13 | 0 | -9.703E-07 | -2.1292E-09 | -1.4844E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 43 | mm | 0.172 | printed | Example 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.538 | mm | 0.03 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 38 | mm | 0.152 | printed | Example 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.538 | mm | 0.03 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 33 | mm | 0.132 | printed | Example 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.538 | mm | 0.03 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
