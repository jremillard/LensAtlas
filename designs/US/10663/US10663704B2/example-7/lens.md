# Zoom lens, 12 elements, 18.5 to 53.3 mm, f/3.63 to 5.55

- lens: US10663704B2/example-7
- source: US10663704B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.3
- f_number: 3.63 to 5.55
- half_field_deg: 38.65 to 14.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging device and method for
manufacturing the zoom lens". It has 12 elements and 2 aspheric surfaces. The focal length is 18.5
to 53.3 mm at f/3.63 to 5.55, with a half field of 38.65 to 14.09 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.63 | 38.65 | 0.8 | 4.20131 | 11.16869 | 22.791714 |
| 2 | 30 | 4.27 | 24.1 | 8.47829 | 2.95126 | 6.36877 | 28.258052 |
| 3 | 53.3 | 5.55 | 14.09 | 14.74203 | 4.23229 | 0.8 | 39.053651 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.198 | 0.8 | 1.84666 / 56.15 | element 1 |
| 2 | 24.4358 | 7.3655 | 1.72916 / 22.71 | element 2 |
| 3 | 211.9356 | d3 | air | asphere |
| 4 | 82.8733 | 0.8 | 1.883 / 31.23 | element 3 |
| 5 | 10.8309 | 6.4839 | air |  |
| 6 | -75.6483 | 0.8 | 1.788 / 26.51 | element 4 |
| 7 | 27.8532 | 0.2 | air |  |
| 8 | 19.3959 | 3.8899 | 1.84666 / 56.15 | element 5 |
| 9 | -68.0805 | d9 | air |  |
| 10 | -27.8595 | 0.8 | 1.806099 / 38.96 | element 6 |
| 11 | -122.2398 | d11 | air |  |
| 12 | 12.8893 | 3.0252 | 1.741 / 23.57 | element 7 |
| 13 | -32.29 | 0.8 | 1.846663 / 56.06 | element 8 |
| 14 | 422.4616 | 0.8347 | air |  |
| 15 | infinity | 2.6582 | air | stop |
| 16 | 24.2267 | 1.3307 | 1.795 / 27.81 | element 9 |
| 17 | 72.2003 | 1.3014 | air |  |
| 18 | 56.1806 | 2.7586 | 1.741 / 23.57 | element 10, asphere |
| 19 | -8.2233 | 0.8 | 1.883 / 31.23 | element 11 |
| 20 | 23.9411 | 1.7172 | air |  |
| 21 | -25.3892 | 1.3324 | 1.64769 / 38.58 | element 12 |
| 22 | -17.5029 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -40.71 | -9.89369E-09 | -2.05283E-09 | 1.18853E-11 | -1.78987E-14 |
| 18 | 3.8409 | -1.61115E-04 | 1.91543E-07 | -6.86409E-08 | 1.2338E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.79 | mm | 0.0912 | printed | lens table of Example 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.65 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.26 | mm | 0.113 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 53.3 | mm | 0.213 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.05 | mm | 0.156 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
