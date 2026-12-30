# Zoom lens, 14 elements, 5.9 to 38.35 mm, f/3.6 to 4.49

- lens: US8055126B2/embodiment-3
- source: US8055126B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 38.35
- f_number: 3.6 to 4.49
- half_field_deg: 34.53 to 5.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens, image capture apparatus, and method for
controlling zoom lens". It has 14 elements and 7 aspheric surfaces. The focal length is 5.9 to 38.35
mm at f/3.6 to 4.49, with a half field of 34.53 to 5.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d19 | d22 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.9 | 3.6 | 34.53 | 0.405 | 11.634 | 8.571 | 0.602 | 3.321 | 1.994431 |
| 2 | 15.01 | 3.88 | 14.09 | 7.128 | 4.911 | 4.278 | 4.627 | 3.589 | 2.014172 |
| 3 | 38.35 | 4.49 | 5.69 | 11.639 | 0.4 | 0.887 | 6.475 | 5.132 | 2.003435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.7149 | 0.6 | 1.92286 / 20.9 | element 1 |
| 2 | 13.6975 | 2.4 | air |  |
| 3 | infinity | 10.5 | 2.00069 / 25.5 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 27.3914 | 2.357 | 1.497 / 81.6 | element 2 |
| 6 | -30.1302 | 0.2 | air |  |
| 7 | 22.4954 | 2.136 | 1.8208 / 42.7 | element 3, asphere |
| 8 | -141.5295 | d8 | air | asphere |
| 9 | 48 | 0.65 | 1.85135 / 40.1 | element 4, asphere |
| 10 | 7.1855 | 1.901 | air | asphere |
| 11 | -12.5461 | 0.765 | 1.83481 / 42.7 | element 5 |
| 12 | 12.8066 | 1.572 | 1.92286 / 20.9 | element 6 |
| 13 | -17.5048 | 0.252 | air |  |
| 14 | -10.3716 | 0.755 | 1.883 / 40.8 | element 7 |
| 15 | -101.0233 | d15 | air |  |
| 16 | 13.6549 | 1.516 | 1.61881 / 63.9 | element 8, asphere |
| 17 | -24.0589 | 0.2 | air | asphere |
| 18 | infinity | 1.5 | air | stop |
| 19 | infinity | d19 | air |  |
| 20 | 16.9864 | 2.278 | 1.58313 / 59.5 | element 9, asphere |
| 21 | -6.8237 | 0.4 | 1.8061 / 33.3 | element 10 |
| 22 | -13.0972 | d22 | air |  |
| 23 | 24.0096 | 0.4 | 1.90366 / 31.3 | element 11 |
| 24 | 7.3787 | d24 | air |  |
| 25 | 10.8706 | 2.574 | 1.48749 / 70.4 | element 12 |
| 26 | -10.6551 | 0.4 | 1.84666 / 23.8 | element 13 |
| 27 | -14.532 | 0.9 | air |  |
| 28 | -23.8103 | 0.4 | 1.8061 / 33.3 | element 14 |
| 29 | -73.6595 | 8.062 | air |  |
| 30 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.59075E-05 | -2.51774E-07 | -1.49729E-09 | -2.51016E-11 |
| 8 | 0 | -3.06037E-05 | -2.1727E-07 | -7.7796E-10 | -1.60777E-11 |
| 9 | 0 | 1.45633E-04 | -4.28229E-07 | -3.29898E-07 | 9.48712E-09 |
| 10 | 0 | 1.00577E-04 | 9.26674E-06 | -9.74615E-07 | 1.87934E-08 |
| 16 | 0 | -8.92383E-06 | 1.32511E-05 | -5.23495E-07 | 4.72708E-08 |
| 17 | 0 | 1.65261E-04 | 1.20884E-05 | -4.19449E-07 | 4.72599E-08 |
| 20 | 0 | -8.65661E-05 | 1.86235E-06 | -3.39148E-08 | 1.15689E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 15.01 | mm | 0.06 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 38.35 | mm | 0.153 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
