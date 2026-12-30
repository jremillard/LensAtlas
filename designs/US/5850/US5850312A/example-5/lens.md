# Zoom lens, 6 elements, 36.2 to 76.4 mm, f/4.7 to 8.24

- lens: US5850312A/example-5
- source: US5850312A
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 76.4
- f_number: 4.7 to 8.24
- half_field_deg: 30.2 to 15.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit zoom lens". It has 6 elements
and one aspheric surface. The focal length is 36.2 to 76.4 mm at f/4.7 to 8.24, with a half field of
30.2 to 15.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d13 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.7 | 30.2 | 3.53 | 12.39 | 8.971945 |
| 2 | 55.3 | 6.13 | 21.15 | 2.93 | 5.77 | 28.371168 |
| 3 | 76.4 | 8.24 | 15.75 | 2.22 | 2.29 | 49.870893 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.608 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 21.259 | d2 | air |  |
| 3 | 1007.218 | 4.96 | 1.69895 / 30.12 | element 2 |
| 4 | 20.203 | 1.07 | air |  |
| 5 | 25.595 | 5.23 | 1.67 / 57.33 | element 3 |
| 6 | -15.361 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -37.603 | 2.88 | 1.62004 / 36.25 | element 4 |
| 9 | -16.955 | 0.11 | air |  |
| 10 | -28.166 | 1.2 | 1.7725 / 49.66 | element 5 |
| 11 | -56.918 | 3.75 | air |  |
| 12 | -14.617 | 1.8 | 1.6968 / 55.52 | element 6 |
| 13 | -215.542 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.5313 | -9.2894E-05 | -7.0841E-07 | -7.3431E-10 | -2.2903E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 55.3 | mm | 0.221 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 76.4 | mm | 0.306 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.97 | mm | 0.05 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.37 | mm | 0.113 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.87 | mm | 0.199 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- r9 is printed as 16.9550. With the minus sign, -16.955, the table gives the three printed focal
  lengths and back focuses; as printed the lens would have a negative focal length. The sign was
  changed.
