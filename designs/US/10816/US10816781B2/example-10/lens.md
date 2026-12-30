# Zoom lens, 15 elements, 7.7 to 581.59 mm, f/2.75 to 6.44

- lens: US10816781B2/example-10
- source: US10816781B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.7 to 581.59
- f_number: 2.75 to 6.44
- half_field_deg: 46.29 to 0.7733
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 15 elements and 4 aspheric surfaces. The focal length is 7.7 to
581.59 mm at f/2.75 to 6.44, with a half field of 46.29 to 0.7733 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d23 | d25 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.7 | 2.75 | 46.29 | 1.144 | 63.81464 | 24.06722 | 7.13476 | 13.25685 | 11.2959 | 1.003489 |
| 2 | 67.58 | 5.02 | 6.723 | 93.67035 | 15.28327 | 2.38004 | 21.29766 | 12.67442 | 38.43652 | 1.014298 |
| 3 | 581.59 | 6.44 | 0.7733 | 144.51292 | 0.57177 | 0.23337 | 14.87916 | 64.04793 | 7.88868 | 1.035065 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 299.113 | 3.74 | 1.8348 / 42.7 | element 1 |
| 2 | 112.365 | 12.9 | 1.437 / 95 | element 2 |
| 3 | 7582.022 | 0.42 | air |  |
| 4 | 132.075 | 9.36 | 1.4978 / 82.6 | element 3 |
| 5 | 631.671 | 0.42 | air |  |
| 6 | 129.95 | 9.78 | 1.4978 / 82.6 | element 4 |
| 7 | 1116.862 | d7 | air |  |
| 8 | 1147.82 | 2.29 | 1.882 / 37.2 | element 5, asphere |
| 9 | 14.801 | 9.78 | air | asphere |
| 10 | -46.021 | 1.87 | 1.8348 / 42.7 | element 6 |
| 11 | 169.618 | 1.04 | air |  |
| 12 | 49.381 | 5.82 | 1.9229 / 20.9 | element 7 |
| 13 | -43.941 | 1.04 | air |  |
| 14 | -36.266 | 1.66 | 1.9108 / 35.3 | element 8 |
| 15 | -220.373 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 19.853 | 4.59 | 1.5533 / 71.7 | element 9, asphere |
| 18 | -43.626 | 4.59 | air | asphere |
| 19 | 52.966 | 0.92 | 1.9108 / 35.3 | element 10 |
| 20 | 22.035 | 3.09 | air |  |
| 21 | -144.583 | 0.92 | 1.834 / 37.2 | element 11 |
| 22 | 55.31 | 4.59 | 1.4978 / 82.6 | element 12 |
| 23 | -23.136 | d23 | air |  |
| 24 | -6040.775 | 1.04 | 1.4875 / 70.3 | element 13 |
| 25 | 52.947 | d25 | air |  |
| 26 | 31.075 | 5.2 | 1.4875 / 70.3 | element 14 |
| 27 | -37.574 | 1.66 | 1.9108 / 35.3 | element 15 |
| 28 | -84.589 | d28 | air |  |
| 29 | infinity | 2.02 | 1.5168 / 63.9 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 5.34E-06 | -5.13E-08 | 1.59E-10 | -1.68E-13 |
| 9 | -0.2565 | 4.24E-06 | -8.79E-08 | -1.7E-11 | 6.06E-13 |
| 17 | 0.0559 | -1.84E-05 | 0 | 0 | 0 |
| 18 | 0 | 1.92E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.7 | mm | 0.05 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 67.58 | mm | 0.27 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 581.59 | mm | 2.33 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
