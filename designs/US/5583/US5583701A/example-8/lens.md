# Zoom lens, 16 elements, 35.855 to 83.95 mm, f/3.6

- lens: US5583701A/example-8
- source: US5583701A
- example: Example 8, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.855 to 83.95
- f_number: 3.6
- half_field_deg: 31.1 to 14.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
one aspheric surface. The focal length is 35.855 to 83.95 mm at f/3.6, with a half field of 31.1 to
14.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.855 | 3.6 | 31.1 | 1.656 | 11.361 | 10.59 | 0.75 | 39.719091 |
| 2 | 53.864 | 3.6 | 21.88 | 8.999 | 6.326 | 5.37 | 15.396 | 39.710659 |
| 3 | 83.95 | 3.6 | 14.45 | 17.215 | 0.868 | 1.668 | 28.392 | 39.700634 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.0406 | 1.2265 | 1.80518 / 25.43 | element 1 |
| 2 | 59.0212 | 7.0158 | 1.713 / 53.84 | element 2 |
| 3 | -257.6238 | 0.11 | air |  |
| 4 | 30.1869 | 3.6292 | 1.497 / 81.61 | element 3 |
| 5 | 46.192 | d5 | air |  |
| 6 | 62.1117 | 1.6175 | 1.81554 / 44.36 | element 4 |
| 7 | 19.0951 | 3.6053 | air |  |
| 8 | 74.6325 | 0.9916 | 1.741 / 52.68 | element 5 |
| 9 | 28.6808 | 0.6949 | air |  |
| 10 | 27.4443 | 2.322 | 1.84666 / 23.78 | element 6 |
| 11 | 61.6827 | 3.3669 | air |  |
| 12 | -26.952 | 0.9622 | 1.691 / 54.84 | element 7 |
| 13 | 151.8739 | 0.6509 | air |  |
| 14 | 57.0254 | 1.5672 | 1.84666 / 23.78 | element 8 |
| 15 | 200.4309 | d15 | air |  |
| 16 | infinity | 0.5714 | air | stop |
| 17 | 84.8622 | 2.2256 | 1.835 / 42.7 | element 9 |
| 18 | -70.3361 | 0.0713 | air |  |
| 19 | 69.1753 | 2.2973 | 1.835 / 42.7 | element 10 |
| 20 | -86.2306 | 0.8876 | air |  |
| 21 | -34.7427 | 1.2 | 1.7552 / 27.51 | element 11 |
| 22 | 230.506 | d22 | air |  |
| 23 | 50.8005 | 3.5048 | 1.835 / 42.7 | element 12 |
| 24 | -48.2129 | 0.8647 | air |  |
| 25 | infinity | 0.9788 | 1.80518 / 25.43 | element 13, asphere |
| 26 | 30.8993 | 2.6091 | air |  |
| 27 | -175.3266 | 1.3348 | 1.741 / 52.68 | element 14 |
| 28 | -94.4305 | d28 | air |  |
| 29 | 105.8868 | 3.6774 | 1.741 / 52.68 | element 15 |
| 30 | -83.7517 | 1.8553 | air |  |
| 31 | -38.8672 | 1.0643 | 1.80518 / 25.43 | element 16 |
| 32 | -51.4329 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0 | -6.1061E-06 | -2.0895E-08 | 1.2709E-10 | -4.1619E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.855 | mm | 0.143 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 53.864 | mm | 0.215 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 83.95 | mm | 0.336 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
