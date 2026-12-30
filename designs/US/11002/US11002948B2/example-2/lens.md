# Zoom lens, 11 elements, 1 to 2.61 mm, f/1.89 to 2.88

- lens: US11002948B2/example-2
- source: US11002948B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.61
- f_number: 1.89 to 2.88
- half_field_deg: 50 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 11 elements and 5 aspheric surfaces. The focal length is 1 to
2.61 mm at f/1.89 to 2.88, with a half field of 50 to 23.5 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.89 | 50 | 3.3044 | 0.5797 | 0.2609 | 0.6649 | 0.6679 |
| 2 | 1.58 | 2.3 | 37.4 | 1.6174 | 0.3623 | 0.61 | 1.0559 | 0.6338 |
| 3 | 2.61 | 2.88 | 23.5 | 0.1739 | 0.3623 | 1.336 | 1.3367 | 0.6351 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.2085 | 0.2029 | 1.7433 / 49.32 | element 1 |
| 2 | 1.3315 | 1.2723 | air | asphere |
| 3 | -3.9249 | 0.1159 | 1.618 / 63.34 | element 2 |
| 4 | -151.5807 | 0.029 | air |  |
| 5 | 6.196 | 0.1159 | 1.58913 / 61.25 | element 3, asphere |
| 6 | 2.4255 | 0.4348 | 1.85026 / 32.35 | element 4 |
| 7 | 13.929 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 1.9675 | 0.4928 | 1.6935 / 53.2 | element 5, asphere |
| 10 | -6.2356 | 0.0399 | air | asphere |
| 11 | 2.9348 | 0.4348 | 1.497 / 81.73 | element 6 |
| 12 | -3.4019 | 0.087 | 1.58144 / 40.98 | element 7 |
| 13 | 1.4464 | 0.3167 | air |  |
| 14 | 4.3273 | 0.087 | 1.69895 / 30.13 | element 8 |
| 15 | 1.6424 | 0.4783 | 1.497 / 81.73 | element 9 |
| 16 | -2.3695 | 0 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | -149.2451 | 0.087 | 1.622625 / 58.16 | element 10 |
| 19 | 2.5464 | d19 | air | asphere |
| 20 | 4.6157 | 0.5797 | 1.618 / 63.34 | element 11 |
| 21 | -4.1401 | d21 | air |  |
| 22 | infinity | 0.0681 | 1.5168 / 63.88 |  |
| 23 | infinity | 0.1178 | air |  |
| 24 | infinity | 0.1014 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.1855 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.0124 | 2.63398E-02 | 2.72615E-03 | 1.05534E-03 | 2.10649E-04 |
| 5 | 0 | -7.06347E-03 | -1.3002E-04 | -2.24125E-04 | 0 |
| 9 | 0 | -1.42932E-02 | 4.43497E-04 | 1.41592E-03 | -2.65282E-05 |
| 10 | 0 | 1.75793E-02 | 5.81535E-04 | 1.22734E-03 | 0 |
| 19 | 0 | 2.91572E-02 | -1.03727E-02 | 3.02524E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 1.14077 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.0 deg, position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.58 | mm | 0.00632 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 1.10668 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 2.61 | mm | 0.0104 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 1.10803 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
