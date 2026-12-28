# Zoom lens, 17 elements, 7.1 to 13.8 mm, f/3.6 to 4.76

- lens: US8019211B2/example-2
- source: US8019211B2
- example: Numerical Example 2, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.1 to 13.8
- f_number: 3.6 to 4.76
- half_field_deg: 59.2 to 37.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 17 elements and 4 aspheric surfaces. The focal length is 7.1 to
13.8 mm at f/3.6 to 4.76, with a half field of 59.2 to 37.54 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d13 | d14 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.1001 | 3.60033 | 59.1986 | 20.339 | 2.6476 | 6.082 | 2.0742 | 15.271107 |
| 2 | 9.7001 | 3.97447 | 49.1415 | 10.3051 | 3.1012 | 4.893 | 4.2594 | 17.502237 |
| 3 | 13.8002 | 4.76205 | 37.5444 | 2.2445 | 6.3193 | 1.5 | 10.2667 | 18.070889 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.4099 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 20.2507 | 8.7233 | air |  |
| 3 | 36.6752 | 2 | 1.8047 / 41 | element 2, asphere |
| 4 | 17.6182 | 3.9654 | air |  |
| 5 | 26.4045 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 11.5604 | 7.1305 | air |  |
| 7 | -173.5691 | 1.5 | 1.60602 / 57.4 | element 4 |
| 8 | 28.9319 | 1.0776 | air | asphere |
| 9 | 40.1429 | 2.5166 | 1.92286 / 20.9 | element 5 |
| 10 | -795.0954 | d10 | air |  |
| 11 | 32.6975 | 1.7655 | 1.75026 / 31.2 | element 6, asphere |
| 12 | -33.1729 | 0.7 | 1.84666 / 23.8 | element 7 |
| 13 | -2661.0584 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 19.6878 | 2.9174 | 1.59983 / 61.5 | element 8 |
| 16 | -14.7332 | 0.7 | 1.82805 / 29.5 | element 9 |
| 17 | 10.8589 | 3.6988 | 1.84666 / 23.8 | element 10 |
| 18 | -30.0907 | 0.5603 | air |  |
| 19 | 44.1314 | 2.2771 | 1.497 / 81.6 | element 11 |
| 20 | -19.6508 | 0.7 | 1.81693 / 33 | element 12 |
| 21 | 11.9614 | 4.2198 | 1.497 / 81.6 | element 13 |
| 22 | -29.4625 | 0.2 | air |  |
| 23 | 373.4861 | 1.8289 | 1.61293 / 37 | element 14 |
| 24 | -60.4288 | d24 | air |  |
| 25 | -19.481 | 0.8 | 1.70386 / 29.3 | element 15 |
| 26 | -23.3084 | 2.4745 | 1.48749 / 70.4 | element 16 |
| 27 | -14.251 | 0.2 | air |  |
| 28 | -22.9914 | 1.2 | 1.8047 / 41 | element 17 |
| 29 | -30.6682 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.99685E-05 | -3.78763E-08 | 9.24137E-11 | -1.31809E-14 | 0 | 0 |
| 8 | 0 | -1.756E-05 | -3.3887E-07 | 2.41772E-09 | -5.36007E-11 | 5.04722E-13 | -2.0974E-15 |
| 11 | 0 | -2.19421E-06 | -2.76971E-07 | 6.79542E-09 | 0 | 0 | 0 |
| 29 | 0 | 5.2009E-05 | 4.94497E-07 | -1.29592E-08 | 1.895E-10 | -9.82156E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.1001 | mm | 0.0284 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.27022 | mm | 0.0611 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.1986 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.7001 | mm | 0.0388 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.50109 | mm | 0.07 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 13.8002 | mm | 0.0552 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.06926 | mm | 0.0723 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
