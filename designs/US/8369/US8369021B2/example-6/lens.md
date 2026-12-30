# Zoom lens, 8 elements, 10.57 to 30 mm, f/2.76 to 5.44

- lens: US8369021B2/example-6
- source: US8369021B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.57 to 30
- f_number: 2.76 to 5.44
- half_field_deg: 40.2 to 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped
therewith, and method for zooming zoom lens system". It has 8 elements and one aspheric surface. The
focal length is 10.57 to 30 mm at f/2.76 to 5.44, with a half field of 40.2 to 15.9 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 10.57 | 2.76 | 40.2 | 26.84096 | 1.07045 | 15.81175 | 4.999945 |
| 2 | 18 | 3.83 | 25.6 | 10.55391 | 6.16931 | 19.98355 | 4.999897 |
| 3 | 30 | 5.44 | 15.9 | 1.28586 | 14.40435 | 26.7213 | 4.999819 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.4396 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 10.1878 | 0.12 | 1.55389 / 38.1 | element 2 |
| 3 | 7.7047 | 8.3448 | air | asphere |
| 4 | 21.4779 | 2.6543 | 1.86074 / 23.1 | element 3 |
| 5 | 38.8092 | d5 | air |  |
| 6 | 32.3261 | 2 | 1.497 / 81.6 | element 4 |
| 7 | -43.4769 | 0.0618 | air |  |
| 8 | infinity | 0.5 | air | stop |
| 9 | 14.5431 | 3 | 1.5168 / 64.1 | element 5 |
| 10 | -24.4746 | 1 | 1.7725 / 49.6 | element 6 |
| 11 | 42.2708 | 6.8153 | air |  |
| 12 | 32.1776 | 1 | 1.834 / 37.2 | element 7 |
| 13 | 9.1722 | 3 | 1.5168 / 64.1 | element 8 |
| 14 | -22.8219 | d14 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 3 | 1.5168 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 3 | -0.9625 | 2.2189E-05 | 1.4059E-05 | -2.767E-07 | 1.8788E-09 | -2.5691E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.57 | mm | 0.0423 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
