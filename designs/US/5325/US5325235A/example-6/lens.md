# Zoom lens, 4 elements, 36.22 to 57.9 mm, f/5.79 to 8.28

- lens: US5325235A/example-6
- source: US5325235A
- example: Example 6, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 57.9
- f_number: 5.79 to 8.28
- half_field_deg: 30.84 to 20.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 4
elements and 2 aspheric surfaces. The focal length is 36.22 to 57.9 mm at f/5.79 to 8.28, with a
half field of 30.84 to 20.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 5.79 | 30.84 | 3.9163 | 6.3165 | 20.98779 |
| 2 | 45.8 | 6.93 | 25.25 | 6.713 | 3.5198 | 32.81954 |
| 3 | 57.9 | 8.28 | 20.46 | 8.9598 | 1.2703 | 47.70738 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.1786 | 3.875 | 1.54771 / 62.83 | element 1 |
| 2 | 9.5139 | d2 | air |  |
| 3 | infinity | 2.011 | air | stop |
| 4 | -6.6277 | 1.058 | 1.7847 / 26.3 | element 2 |
| 5 | -10.3059 | 1 | air |  |
| 6 | 31.3906 | 2.76 | 1.56883 / 56.34 | element 3 |
| 7 | -8.7333 | d7 | air | asphere |
| 8 | -24.1341 | 1.799 | 1.56873 / 63.16 | element 4, asphere |
| 9 | 37.8565 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0159 | 2.2375E-04 | 3.3182E-06 | 2.0903E-07 | 5.8505E-09 |
| 8 | 0.5619 | 6.352E-05 | 2.2259E-06 | 3.832E-08 | -4.3135E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 45.8 | mm | 0.183 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 57.9 | mm | 0.232 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.99 | mm | 0.084 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.82 | mm | 0.131 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.69 | mm | 0.191 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
