# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.89 to 2.88

- lens: US10678034B2/example-7
- source: US10678034B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.89 to 2.88
- half_field_deg: 54.1 to 29.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.89 to 2.88, with a half field of
54.1 to 29.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.89 | 54.1 | 26.014 | 6.348 | 3 | 3.47 | 14.768 | 27.2 |
| 2 | 23.5 | 2.89 | 40.7 | 8 | 17.201 | 10.164 | 4.52 | 4.813 | 36.102 |
| 3 | 34 | 2.88 | 29.4 | 3.463 | 6.207 | 25.693 | 2 | 1.2 | 42.239 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.42947 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 17.07497 | 11.709 | air | asphere |
| 3 | -200 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 109.91543 | 1.9 | air |  |
| 5 | -693.49354 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 49.25847 | 1.2 | air |  |
| 7 | 50.08128 | 4.923 | 1.7552 / 27.6 | element 4 |
| 8 | -295.1227 | d8 | air |  |
| 9 | 56.93713 | 4.745 | 1.64769 / 33.7 | element 5 |
| 10 | -156.65949 | 0.1 | air |  |
| 11 | 47.36415 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 21.40251 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 47.99942 | d13 | air |  |
| 14 | 45.23118 | 6.615 | 1.497 / 81.7 | element 8 |
| 15 | -36.27556 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -49.0212 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -34.76577 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | -208.11349 | 0.1 | air |  |
| 20 | 1901.4719 | 3.098 | 1.84666 / 23.8 | element 11 |
| 21 | -49.48608 | d21 | air |  |
| 22 | -126.18353 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 29.00114 | 3.536 | 1.80518 / 25.4 | element 13 |
| 24 | 83.38799 | d24 | air | asphere |
| 25 | 32.33148 | 7.547 | 1.497 / 81.7 | element 14 |
| 26 | -47.61976 | 0.1 | air |  |
| 27 | 54.51882 | 7.863 | 1.497 / 81.7 | element 15 |
| 28 | -28 | 1.5 | 1.7495 / 35.2 | element 16 |
| 29 | 206.0499 | 0.5 | air |  |
| 30 | 66.17138 | 6.083 | 1.497 / 81.7 | element 17 |
| 31 | -60 | 2 | 1.8061 / 41 | element 18 |
| 32 | 861.15398 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.17332E-07 | 5.06827E-10 | -3.44033E-12 | 4.39234E-15 |
| 2 | -1 | 2.76313E-06 | 5.96322E-09 | 1.96762E-11 | -9.83208E-14 |
| 3 | 0 | -3.91032E-06 | 1.30563E-09 | 7.32124E-12 | -8.19441E-14 |
| 24 | 0 | -1.84007E-06 | -1.52537E-09 | 3.88829E-11 | -1.13936E-13 |
| 32 | 0 | 1.32449E-05 | 9.9852E-09 | -1.19528E-11 | 7.08648E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.2 | mm | 0.109 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.1 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.104 | mm | 0.144 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.7 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.239 | mm | 0.169 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 29.4 deg, position 3 | 20 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
