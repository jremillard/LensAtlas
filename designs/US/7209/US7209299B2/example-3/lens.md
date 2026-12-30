# Zoom lens, 16 elements, 24.715 to 116.18 mm, f/3.6 to 5.9

- lens: US7209299B2/example-3
- source: US7209299B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.715 to 116.18
- f_number: 3.6 to 5.9
- half_field_deg: 42.13 to 10.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Vibration reduction zoom lens system". It has 16
elements and 2 aspheric surfaces. The focal length is 24.715 to 116.18 mm at f/3.6 to 5.9, with a
half field of 42.13 to 10.15 degrees. The table gives 3 positions.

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
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.715 | 3.605 | 42.135 | 2.1645 | 19.9929 | 2.9356 | 16.9818 | 38.285844 |
| 2 | 70 | not given | not given | 22.0508 | 7.1483 | 15.934 | 3.9834 | 51.284459 |
| 3 | 116.18 | 5.902 | 10.15 | 34.6978 | 3.2832 | 18.9269 | 0.9905 | 54.277357 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.4404 | 1.9 | 1.84666 / 23.78 | element 1 |
| 2 | 64.189 | 7 | 1.755 / 52.32 | element 2 |
| 3 | 41868.083 | 0.1 | air |  |
| 4 | 49.2996 | 4.85 | 1.804 / 46.58 | element 3 |
| 5 | 114.2131 | d5 | air |  |
| 6 | 96.1218 | 0.04 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 85.6443 | 1.35 | 1.83481 / 42.72 | element 5 |
| 8 | 13.3745 | 6.55 | air |  |
| 9 | -50.035 | 0.9 | 1.83481 / 42.72 | element 6 |
| 10 | 39.7947 | 0.1 | air |  |
| 11 | 25.5984 | 5.5 | 1.78472 / 25.68 | element 7 |
| 12 | -28.1577 | 0.11 | air |  |
| 13 | -26.6982 | 0.9 | 1.83481 / 42.72 | element 8 |
| 14 | -10125.281 | d14 | air |  |
| 15 | 32.5433 | 0.8 | 1.80518 / 25.43 | element 9 |
| 16 | 18.448 | 4.7 | 1.49782 / 82.52 | element 10 |
| 17 | -32.0248 | 0.5 | air |  |
| 18 | 27.2447 | 3 | 1.513419 / 63.98 | element 11, asphere |
| 19 | 137.0245 | d19 | air |  |
| 20 | -74.9109 | 2.25 | 1.84666 / 23.78 | element 12 |
| 21 | -19.8416 | 0.06 | air |  |
| 22 | -19.1953 | 0.8 | 1.83481 / 42.72 | element 13 |
| 23 | 84.8898 | d23 | air |  |
| 24 | 124.4234 | 6.45 | 1.49782 / 82.52 | element 14 |
| 25 | -25.2886 | 0.1 | air |  |
| 26 | 76.957 | 4.7 | 1.48749 / 70.41 | element 15 |
| 27 | -51.0732 | 4.3 | air |  |
| 28 | -22.8139 | 1.1 | 1.84666 / 23.78 | element 16 |
| 29 | -66.6924 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -3.9054 | 4.5547E-06 | -4.3828E-09 | -3.8574E-11 | 7.1398E-14 | 1.2504E-16 |
| 18 | -0.022 | -1.1742E-06 | 1.8701E-08 | -3.8781E-10 | 2.792E-12 | -3.9268E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.715 | mm | 0.0989 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.2859 | mm | 0.153 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.2842 | mm | 0.205 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 116.18 | mm | 0.465 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.2772 | mm | 0.217 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the lens table does not have it. The text says that the third lens group begins with the
  aperture stop, without a distance, so it is taken at the first surface of that group.
