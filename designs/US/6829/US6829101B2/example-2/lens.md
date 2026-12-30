# Zoom lens, 11 elements, 6.41052 to 62.69826 mm, f/2.8208 to 3.6062

- lens: US6829101B2/example-2
- source: US6829101B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.41052 to 62.69826
- f_number: 2.8208 to 3.6062
- half_field_deg: 30.3 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 6.41052 to 62.69826 mm at f/2.8208 to
3.6062, with a half field of 30.3 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.41052 | 2.8208 | 30.3 | 0.85 | 23.58679 | 5.09606 | 4.20733 | 4.88161 |
| 2 | 19.89499 | 3.498 | 10.4 | 12.95959 | 11.47731 | 1.00119 | 5.42781 | 7.7559 |
| 3 | 62.69826 | 3.6062 | 3.3 | 22.23615 | 2.2 | 0.8 | 10.92865 | 2.45661 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.0101 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 29.5441 | 6.7 | 1.48749 / 70.23 | element 2 |
| 3 | -274.6902 | 0.1 | air |  |
| 4 | 25.578 | 4.1 | 1.618 / 63.33 | element 3 |
| 5 | 79.769 | d5 | air |  |
| 6 | 92.3771 | 1.1 | 1.883 / 40.76 | element 4 |
| 7 | 8.1665 | 4.3 | air |  |
| 8 | -19.9989 | 0.85 | 1.51742 / 52.43 | element 5 |
| 9 | 10.6201 | 3.2 | 1.84666 / 23.78 | element 6 |
| 10 | 84.7023 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.296 | 3 | 1.58913 / 61.15 | element 7, asphere |
| 13 | -12.9869 | 0.7 | 1.801 / 34.97 | element 8 |
| 14 | -23.1751 | 0.15 | air |  |
| 15 | 7.8786 | 2.2 | 1.497 / 81.54 | element 9 |
| 16 | -68.1977 | 0.7 | 1.834 / 37.16 | element 10 |
| 17 | 4.7984 | d17 | air |  |
| 18 | 12.3782 | 2.7 | 1.58913 / 61.15 | element 11, asphere |
| 19 | -35.1364 | d19 | air | asphere |
| 20 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.1 | 1.54771 / 62.84 |  |
| 22 | infinity | 0.8 | air |  |
| 23 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.2005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.9581 | 6.7652E-05 | 9.429E-08 | 7.837E-09 | 0 |
| 18 | 0.002 | -2.8798E-04 | -2.7305E-06 | 8.1674E-08 | -1.0557E-08 |
| 19 | 29.8553 | -2.5179E-04 | -6.7828E-06 | 2.9431E-07 | -9.8389E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41052 | mm | 0.0256 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 19.89499 | mm | 0.0796 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 62.69826 | mm | 0.251 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
