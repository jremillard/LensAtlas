# Zoom lens, 6 elements, 39.33 to 77.2 mm, f/4.08 to 8

- lens: US5459616A/example-8
- source: US5459616A
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 77.2
- f_number: 4.08 to 8
- half_field_deg: 28.77 to 15.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system". It has 6
elements and 2 aspheric surfaces. The focal length is 39.33 to 77.2 mm at f/4.08 to 8, with a half
field of 28.77 to 15.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.08 | 28.775 | 10.985 | 10.400655 |
| 2 | 55.1 | 5.71 | 22.915 | 6.326 | 24.292991 |
| 3 | 77.2 | 8 | 15.63 | 3 | 43.75974 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.0063 | 2.0118 | 1.6425 / 58.37 | element 1 |
| 2 | 38.564 | 1.3087 | air |  |
| 3 | -22.9994 | 1.2 | 1.834 / 37.16 | element 2 |
| 4 | 107.0105 | 3.9634 | air |  |
| 5 | 17.3615 | 4 | 1.52542 / 64.55 | element 3 |
| 6 | -21.9148 | 0.2 | air |  |
| 7 | -45.5956 | 1.7893 | 1.49241 / 57.66 | element 4 |
| 8 | -31.0525 | 0.8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -59.254 | 2.5 | 1.49241 / 57.66 | element 5, asphere |
| 11 | -27.6428 | 5.094 | air |  |
| 12 | -9.9 | 1.6 | 1.72916 / 54.68 | element 6 |
| 13 | -38.8545 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 20.7285 | 1.8022E-04 | 1.8211E-06 | -2.4109E-08 | 1.3635E-09 |
| 10 | 38.2266 | 9.8006E-05 | 4.7914E-07 | 1.6619E-08 | -2.7174E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.4 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 55.1 | mm | 0.22 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.29 | mm | 0.0972 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.76 | mm | 0.175 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
