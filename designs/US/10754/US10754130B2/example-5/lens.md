# Zoom lens, 12 elements, 1 to 28.143 mm, f/3.49 to 7.2

- lens: US10754130B2/example-5
- source: US10754130B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 28.143
- f_number: 3.49 to 7.2
- half_field_deg: 43.27 to 1.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 12 elements and 5 aspheric surfaces. The focal length is 1 to
28.143 mm at f/3.49 to 7.2, with a half field of 43.27 to 1.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.49292 | 43.2715 | 0.16238 | 6.44128 | 0.34196 | 2.19548 | 0.191843 |
| 2 | 5.26819 | 5.24406 | 9.4359 | 4.1465 | 1.8658 | 3.11922 | 1.34083 | 0.192228 |
| 3 | 28.14298 | 7.19777 | 1.82423 | 7.53733 | 0.38271 | 2.51099 | 3.71641 | 0.192088 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.48687 | 0.2144 | 1.85026 / 32.35 | element 1 |
| 2 | 6.20885 | 0.74474 | 1.497 / 81.73 | element 2 |
| 3 | 895.84648 | 0.02257 | air |  |
| 4 | 7.23066 | 0.57548 | 1.60311 / 60.69 | element 3 |
| 5 | 296.15291 | d5 | air |  |
| 6 | -59.4401 | 0.13541 | 1.7433 / 49.26 | element 4, asphere |
| 7 | 1.40642 | 0.8621 | air |  |
| 8 | -3.11726 | 0.12412 | 1.7725 / 49.62 | element 5 |
| 9 | 9.19918 | 0.04514 | air |  |
| 10 | 3.73558 | 0.36109 | 1.94595 / 17.98 | element 6 |
| 11 | 41.38655 | d11 | air |  |
| 12 | infinity | 0.15798 | air | stop |
| 13 | 1.69538 | 0.4965 | 1.59201 / 67.05 | element 7, asphere |
| 14 | -7.40012 | 0.02257 | air | asphere |
| 15 | 1.43543 | 0.45136 | 1.497 / 81.73 | element 8 |
| 16 | -17.71365 | 0.09027 | 1.881 / 40.15 | element 9 |
| 17 | 1.18114 | 0.15798 | air |  |
| 18 | 3.80264 | 0.33852 | 1.497 / 81.73 | element 10 |
| 19 | -4.73674 | d19 | air |  |
| 20 | 4.51978 | 0.15798 | 1.4971 / 81.49 | element 11 |
| 21 | 1.6759 | d21 | air | asphere |
| 22 | 2.36964 | 0.55292 | 1.5311 / 55.91 | element 12, asphere |
| 23 | -14.37779 | 0.13992 | air |  |
| 24 | infinity | 0.18054 | 1.5168 / 63.88 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.53111E-03 | -5.29962E-04 | 2.79967E-05 |
| 13 | 0.0353 | -9.40131E-03 | 0 | 0 |
| 14 | 0 | 1.6637E-02 | 1.70818E-03 | 0 |
| 21 | 0 | -7.27088E-05 | 0 | 0 |
| 22 | 1.6984 | -4.38768E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.19184 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 5.26819 | mm | 0.0211 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.19219 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 28.14298 | mm | 0.113 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.19194 | mm | 0.0141 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
