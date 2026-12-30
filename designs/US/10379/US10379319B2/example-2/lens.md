# Zoom lens, 17 elements, 16.48 to 33.95 mm, f/2.83

- lens: US10379319B2/example-2
- source: US10379319B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 2.83
- half_field_deg: 54 to 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 17 elements and 7 aspheric surfaces. The focal length is 16.48 to
33.95 mm at f/2.83, with a half field of 54 to 31.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d22 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.83 | 54 | 28.797 | 2 | 7.292 | 4.346 | 18.068557 |
| 2 | 25.21 | 2.83 | 39.9 | 9.141 | 5.812 | 3.48 | 17.791 | 18.47881 |
| 3 | 33.95 | 2.83 | 31.7 | 0.5 | 7.792 | 1.5 | 32.643 | 18.059432 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.35843 | 2 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 19.65231 | 7.423 | air | asphere |
| 3 | 60.85659 | 2 | 1.90043 / 37.4 | element 2 |
| 4 | 26.46067 | 12.865 | air |  |
| 5 | -37.68469 | 2 | 1.49782 / 82.6 | element 3 |
| 6 | 319.60622 | 0.15 | air |  |
| 7 | 98.35638 | 6.315 | 2.001 / 29.1 | element 4 |
| 8 | -91.84642 | d8 | air |  |
| 9 | 45.12179 | 9.169 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -32.35918 | 1.5 | 1.6516 / 58.6 | element 6 |
| 11 | -70.79534 | 1.426 | air |  |
| 12 | 116.3634 | 1.5 | 1.51742 / 52.2 | element 7 |
| 13 | 36.40999 | 6.847 | air |  |
| 14 | 27.7649 | 1.5 | 1.845 / 23.9 | element 8 |
| 15 | 21.11208 | 12.352 | 1.48749 / 70.3 | element 9 |
| 16 | -40.48676 | 1.5 | 1.79173 / 26 | element 10 |
| 17 | -63.27082 | d17 | air |  |
| 18 | infinity | 3.5 | air |  |
| 19 | -209.12746 | 1.5 | 1.744 / 44.8 | element 11 |
| 20 | 27.47317 | 3.887 | 1.80244 / 25.6 | element 12 |
| 21 | 62.77212 | 1 | air | asphere |
| 22 | infinity | d22 | air |  |
| 23 | 26.82011 | 7.501 | 1.49782 / 82.6 | element 13 |
| 24 | -55.69746 | 1.5 | 1.88202 / 37.2 | element 14 |
| 25 | -89.72149 | 0.15 | air | asphere |
| 26 | 63.20031 | 1.5 | 1.90043 / 37.4 | element 15 |
| 27 | 19.07631 | 7.703 | 1.49782 / 82.6 | element 16 |
| 28 | 80.36061 | d28 | air |  |
| 29 | -135 | 5.077 | 1.7725 / 49.5 | element 17, asphere |
| 30 | -44.25947 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.9125 | -2.78056E-06 | 3.66529E-09 | -2.32659E-12 | 7.29739E-16 |
| 2 | -0.8744 | -1.66529E-06 | 1.18889E-09 | 5.12891E-12 | -1.72885E-16 |
| 9 | 0 | -3.12858E-06 | -1.15459E-09 | 5.52871E-12 | -7.23502E-15 |
| 21 | 0.3639 | -1.54769E-07 | -2.66171E-08 | 2.07963E-10 | -5.54299E-13 |
| 25 | 0 | 1.15286E-05 | 7.02471E-09 | -1.60325E-11 | -9.68792E-14 |
| 29 | 0 | 1.1224E-05 | -4.41692E-08 | 1.19461E-10 | -1.22999E-13 |
| 30 | 0 | 1.62814E-05 | -5.22346E-08 | 1.25318E-10 | -1.19716E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.069 | mm | 0.0723 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 25.21 | mm | 0.101 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.479 | mm | 0.0739 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.059 | mm | 0.0722 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
