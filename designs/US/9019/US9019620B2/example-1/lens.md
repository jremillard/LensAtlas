# Zoom lens, 17 elements, 11.201 to 22.496 mm, f/3.58 to 4.61

- lens: US9019620B2/example-1
- source: US9019620B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.201 to 22.496
- f_number: 3.58 to 4.61
- half_field_deg: 51.73 to 32.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image sensing optical device and
digital appliance". It has 17 elements and 4 aspheric surfaces. The focal length is 11.201 to 22.496
mm at f/3.58 to 4.61, with a half field of 51.73 to 32.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 11.201 | 3.58 | 51.735 | 27.863 | 1.5 | 5.527 | 14.780035 |
| 2 | 16.848 | 4.095 | 40.125 | 11.857 | 2.706 | 4.32 | 18.758915 |
| 3 | 22.496 | 4.61 | 32.261 | 3.92 | 3.708 | 3.318 | 22.701862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.924 | 2.3 | 1.83481 / 42.72 | element 1 |
| 2 | 17.71 | 5.487 | air |  |
| 3 | 34.394 | 1.7 | 1.8061 / 40.4 | element 2, asphere |
| 4 | 15.731 | 9.026 | air | asphere |
| 5 | 22.325 | 9.744 | 1.64769 / 33.84 | element 3 |
| 6 | -23.228 | 0.01 | 1.514 / 42.84 | element 4 |
| 7 | -23.228 | 1.3 | 1.7725 / 49.62 | element 5 |
| 8 | 44.093 | d8 | air |  |
| 9 | infinity | 2.27 | air | stop |
| 10 | 20.881 | 3.792 | 1.71736 / 29.5 | element 6 |
| 11 | -11.26 | 0.01 | 1.514 / 42.84 | element 7 |
| 12 | -11.26 | 0.6 | 1.83481 / 42.72 | element 8 |
| 13 | 122.631 | 1.063 | air |  |
| 14 | 27.41 | 3.163 | 1.497 / 81.61 | element 9 |
| 15 | -14.907 | 0.978 | air |  |
| 16 | -13.79 | 0.6 | 1.74077 / 27.76 | element 10 |
| 17 | 14.948 | 0.01 | 1.514 / 42.84 | element 11 |
| 18 | 14.948 | 3.046 | 1.59282 / 68.62 | element 12 |
| 19 | -38.631 | 0.85 | air |  |
| 20 | 24.676 | 4.46 | 1.58913 / 61.15 | element 13, asphere |
| 21 | -15.118 | d21 | air | asphere |
| 22 | 47.667 | 0.7 | 1.7495 / 35.04 | element 14 |
| 23 | 12.602 | d23 | air |  |
| 24 | 46.578 | 4.813 | 1.78472 / 25.72 | element 15 |
| 25 | -9.457 | 0.01 | 1.514 / 42.84 | element 16 |
| 26 | -9.457 | 0.9 | 1.91082 / 35.25 | element 17 |
| 27 | 40.891 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 9.169E-05 | -3.2158E-07 | -2.3699E-10 | 5.1922E-12 | -1.0388E-14 |
| 4 | 0 | 7.7431E-05 | -4.8973E-08 | -6.466E-09 | 4.0731E-11 | -9.3837E-14 |
| 20 | 0 | -9.8383E-05 | -1.6125E-06 | 2.6597E-08 | -8.9345E-10 | 0 |
| 21 | 0 | 2.647E-05 | -1.5598E-06 | 1.7659E-08 | -5.7028E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.201 | mm | 0.0448 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.783 | mm | 0.0591 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 16.848 | mm | 0.0674 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 22.496 | mm | 0.09 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
