# Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.56 to 5.97

- lens: US7738183B2/example-6
- source: US7738183B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.69 to 21.6
- f_number: 2.56 to 5.97
- half_field_deg: 32.76 to 7.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 4.69 to 21.6 mm at f/2.56
to 5.97, with a half field of 32.76 to 7.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.69 | 2.56 | 32.76 | 20.87 | 3.36 | 5.08 | 0.500118 |
| 2 | 12.68 | 4.13 | 13.39 | 5.51 | 14.14 | 4.61 | 0.490169 |
| 3 | 21.6 | 5.97 | 7.95 | 2.03 | 25.79 | 3.27 | 0.471435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.325 | 1.8 | 1.883 / 40.8 | element 1 |
| 2 | 5.347 | 2.55 | air | asphere |
| 3 | 9.218 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 15.325 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 9.34 | 1.5 | 1.48749 / 70.2 | element 3 |
| 7 | 31.471 | 0.1 | air |  |
| 8 | 6.49 | 2.5 | 1.83307 / 52.6 | element 4, asphere |
| 9 | -11.055 | 0.85 | 1.8061 / 33.3 | element 5 |
| 10 | 4.668 | 0.7 | air |  |
| 11 | 16.282 | 1.3 | 1.53172 / 48.8 | element 6 |
| 12 | -21.966 | d12 | air |  |
| 13 | 21.183 | 1.2 | 1.83307 / 52.6 | element 7 |
| 14 | -588.189 | d14 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.66441 | 8.93016E-04 | 1.53043E-06 | -7.01058E-08 | 1.73458E-09 |
| 8 | -0.342295 | -2.59129E-05 | 5.83696E-07 | -6.75585E-08 | 7.25435E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 12.68 | mm | 0.0507 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 21.6 | mm | 0.0864 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
