# Zoom lens, 19 elements, 9.27 to 130.95 mm, f/4.11 to 5.71

- lens: US9453993B2/example-3
- source: US9453993B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 9.27 to 130.95
- f_number: 4.11 to 5.71
- half_field_deg: 42.66 to 3.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and production method for variable magnification optical system". It has 19 elements and 3
aspheric surfaces. The focal length is 9.27 to 130.95 mm at f/4.11 to 5.71, with a half field of
42.66 to 3.37 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d16 | d28 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.27001 | 4.11 | 42.66459 | 2.1 | 24.57776 | 5.01075 | 2.25 | 1.15583 | 14.049289 |
| 2 | 17.98649 | 5.12 | 22.98882 | 14.22823 | 16.2784 | 3.17327 | 4.08748 | 11.01481 | 14.049174 |
| 3 | 60.50024 | 5.73 | 7.25983 | 35.96983 | 5.38702 | 4.36075 | 2.9 | 29.01229 | 14.04909 |
| 4 | 89.5004 | 5.75 | 4.9313 | 41.57489 | 3.71762 | 3.46075 | 3.8 | 32.10086 | 14.04903 |
| 5 | 130.95047 | 5.71 | 3.37079 | 45.70436 | 2.2 | 1.8 | 5.46075 | 34.42483 | 14.049033 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.4935 | 1.635 | 1.95 / 29.37 | element 1 |
| 2 | 42.2502 | 8.5971 | 1.49782 / 82.57 | element 2 |
| 3 | -244.5599 | 0.1 | air |  |
| 4 | 43.528 | 4.7901 | 1.83481 / 42.73 | element 3 |
| 5 | 290.5464 | d5 | air |  |
| 6 | 500 | 1 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 9.0471 | 4.3168 | air |  |
| 8 | -20.3544 | 1 | 1.90366 / 31.27 | element 5 |
| 9 | 42.4575 | 0.7313 | air |  |
| 10 | 28.0881 | 4.0634 | 1.80809 / 22.74 | element 6 |
| 11 | -12.5975 | 1 | 1.883 / 40.66 | element 7 |
| 12 | -38.6924 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 31.6163 | 1 | 1.883 / 40.66 | element 8 |
| 15 | 15.7262 | 3.3464 | 1.59319 / 67.9 | element 9 |
| 16 | -39.3012 | d16 | air |  |
| 17 | 13.5 | 9.6782 | 1.717 / 47.98 | element 10 |
| 18 | -38.7323 | 1 | 1.883 / 40.66 | element 11 |
| 19 | 11.8099 | 2 | air |  |
| 20 | 19.9976 | 3.2554 | 1.5168 / 63.88 | element 12 |
| 21 | -12.011 | 1 | 1.85026 / 32.35 | element 13 |
| 22 | -20.9691 | 1.5 | air |  |
| 23 | -39.8308 | 1 | 1.95 / 29.37 | element 14 |
| 24 | 10.4776 | 3.5701 | 1.6727 / 32.19 | element 15 |
| 25 | -30.1182 | 0.5349 | air |  |
| 26 | 36.6513 | 5.1773 | 1.58144 / 40.98 | element 16 |
| 27 | -8.5118 | 1 | 1.8208 / 42.71 | element 17 |
| 28 | -28.2741 | d28 | air | asphere |
| 29 | -40 | 1.9141 | 1.49782 / 82.57 | element 18 |
| 30 | -18.1052 | 1 | 1.83441 / 37.28 | element 19 |
| 31 | -22.6207 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -4.8195 | 4.21558E-05 | -2.17082E-07 | -2.45102E-09 | 5.51411E-11 | -2.8595E-13 |
| 28 | 0 | -6.70317E-05 | -2.8299E-07 | 5.39592E-10 | -1.47007E-11 | 0 |
| 31 | 0 | 2.67692E-05 | 2.52197E-08 | -6.04092E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27001 | mm | 0.0371 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.04945 | mm | 0.0562 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.66459 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 17.98649 | mm | 0.0719 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.04946 | mm | 0.0562 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 60.50024 | mm | 0.242 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.04979 | mm | 0.0562 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 89.5004 | mm | 0.358 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 14.04987 | mm | 0.0562 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 130.95047 | mm | 0.524 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 14.04999 | mm | 0.0655 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
