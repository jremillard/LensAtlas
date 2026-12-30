# Zoom lens, 5 elements, 38.9 to 101.9 mm, f/4.61 to 9.99

- lens: US5850312A/example-3
- source: US5850312A
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 101.9
- f_number: 4.61 to 9.99
- half_field_deg: 28.65 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit zoom lens". It has 5 elements
and 3 aspheric surfaces. The focal length is 38.9 to 101.9 mm at f/4.61 to 9.99, with a half field
of 28.65 to 12 degrees. The table gives 3 positions.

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
| 1 | 38.9 | 4.61 | 28.65 | 2.47 | 16.04 | 10.597907 |
| 2 | 70.2 | 7.52 | 17.15 | 2.8 | 6.17 | 42.093319 |
| 3 | 101.9 | 9.99 | 12 | 2.8 | 2.35 | 74.017078 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.622 | 5 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -37.255 | d2 | air | asphere |
| 3 | -59.662 | 8.01 | 1.51633 / 64.15 | element 2 |
| 4 | -9.297 | 1.13 | 1.84666 / 23.78 | element 3 |
| 5 | -11.556 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -57.108 | 3.76 | 1.61293 / 37 | element 4 |
| 8 | -19.109 | 4.16 | air |  |
| 9 | -12.039 | 1.8 | 1.755 / 52.33 | element 5, asphere |
| 10 | -304.105 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.5037E-06 | 6.7721E-07 | -1.197E-09 | 0 |
| 2 | 0 | 1.3326E-04 | 1.3112E-06 | 1.2946E-08 | 0 |
| 9 | -0.2218 | 2.5048E-05 | 1.1094E-07 | 1.2981E-09 | -6.951E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 70.2 | mm | 0.281 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.6 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.09 | mm | 0.168 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.02 | mm | 0.296 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
