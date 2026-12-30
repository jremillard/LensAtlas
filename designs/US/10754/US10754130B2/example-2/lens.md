# Zoom lens, 14 elements, 1 to 32.912 mm, f/3.5 to 7.21

- lens: US10754130B2/example-2
- source: US10754130B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 32.912
- f_number: 3.5 to 7.21
- half_field_deg: 43.36 to 1.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 14 elements and 5 aspheric surfaces. The focal length is 1 to
32.912 mm at f/3.5 to 7.21, with a half field of 43.36 to 1.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.49744 | 43.358 | 0.15757 | 6.00017 | 0.33848 | 2.23541 | 0.181447 |
| 2 | 5.71106 | 5.36903 | 8.75048 | 5.17089 | 1.70681 | 3.21853 | 1.60096 | 0.181444 |
| 3 | 32.91198 | 7.20657 | 1.5531 | 9.19724 | 0.38458 | 3.12792 | 3.2699 | 0.181446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.30731 | 0.21445 | 1.85026 / 32.35 | element 1 |
| 2 | 8.20516 | 0.81264 | 1.497 / 81.73 | element 2 |
| 3 | -54.40637 | 0.02257 | air |  |
| 4 | 8.16855 | 0.59819 | 1.603 / 65.44 | element 3 |
| 5 | 59.30568 | d5 | air |  |
| 6 | 16.23347 | 0.11287 | 1.83481 / 42.73 | element 4 |
| 7 | 1.53193 | 0.80587 | air |  |
| 8 | -2.81111 | 0.11287 | 1.83481 / 42.73 | element 5 |
| 9 | 20.5414 | 0.02257 | air |  |
| 10 | 4.42377 | 0.48533 | 1.92286 / 20.88 | element 6 |
| 11 | -4.48371 | 0.11287 | air |  |
| 12 | -2.90243 | 0.11287 | 1.7433 / 49.32 | element 7, asphere |
| 13 | -60.00784 | d13 | air | asphere |
| 14 | infinity | 0.15801 | air | stop |
| 15 | 1.50262 | 0.56433 | 1.61881 / 63.86 | element 8, asphere |
| 16 | -6.7184 | 0.02257 | air | asphere |
| 17 | 3.52986 | 0.38375 | 1.497 / 81.73 | element 9 |
| 18 | -6.42953 | 0.09029 | 1.881 / 40.15 | element 10 |
| 19 | 1.33738 | 0.09932 | air |  |
| 20 | 1.94854 | 0.42889 | 1.497 / 81.73 | element 11 |
| 21 | -3.57352 | d21 | air |  |
| 22 | 3.0964 | 0.32731 | 1.7552 / 27.57 | element 12 |
| 23 | -27.06478 | 0.09029 | 1.834 / 37.18 | element 13 |
| 24 | 1.75812 | d24 | air |  |
| 25 | 2.44724 | 0.47404 | 1.5311 / 55.91 | element 14, asphere |
| 26 | 45.14673 | 0.13544 | air |  |
| 27 | infinity | 0.1761 | 1.5168 / 63.88 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | 0 | -1.21411E-02 | -3.11751E-03 |
| 13 | 0 | -1.22432E-02 | -7.31472E-04 |
| 15 | -0.2902 | -9.58411E-03 | 0 |
| 16 | 0 | 2.01896E-02 | -1.97926E-03 |
| 25 | 2.2882 | -6.5382E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.18143 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 5.71106 | mm | 0.0228 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.18143 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 32.91198 | mm | 0.132 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.18141 | mm | 0.0165 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
