# Zoom lens, 5 elements, 36 to 76.5 mm, f/4.63 to 8.26

- lens: US5850312A/example-4
- source: US5850312A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 76.5
- f_number: 4.63 to 8.26
- half_field_deg: 30.4 to 15.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit zoom lens". It has 5 elements
and 3 aspheric surfaces. The focal length is 36 to 76.5 mm at f/4.63 to 8.26, with a half field of
30.4 to 15.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d10 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.63 | 30.4 | 4.83 | 13.31 | 10.478771 |
| 2 | 55.8 | 6.19 | 21.05 | 5.55 | 5.45 | 31.730511 |
| 3 | 76.5 | 8.26 | 15.75 | 3.44 | 1.58 | 53.926324 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.684 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 61.627 | d2 | air |  |
| 3 | -34.829 | 8.15 | 1.56883 / 56.34 | element 2, asphere |
| 4 | -7.293 | 2.38 | 1.76182 / 26.52 | element 3 |
| 5 | -10.595 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -164.318 | 2.32 | 1.59551 / 39.21 | element 4 |
| 8 | -34.286 | 5.58 | air | asphere |
| 9 | -13.433 | 1.8 | 1.6935 / 53.23 | element 5 |
| 10 | 44509.3797 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.3489E-05 | 6.4043E-08 | 1.9443E-09 | 0 |
| 3 | -1.678 | -1.7571E-04 | -1.3611E-06 | -3.6953E-08 | 4.5263E-10 |
| 8 | -15.4239 | -7.8313E-05 | 1.3324E-07 | -1.4315E-09 | 6.7894E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 55.8 | mm | 0.223 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 76.5 | mm | 0.306 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.48 | mm | 0.05 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.73 | mm | 0.127 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.93 | mm | 0.216 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The term of surface 3 printed as A5 is A6: the formula has only even powers.
