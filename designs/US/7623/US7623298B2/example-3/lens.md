# Zoom lens, 13 elements, 5.2 to 34.99 mm, f/3.82 to 5.1

- lens: US7623298B2/example-3
- source: US7623298B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 34.99
- f_number: 3.82 to 5.1
- half_field_deg: 40.28 to 6.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera apparatus, and portable
information terminal apparatus". It has 13 elements and 6 aspheric surfaces. The focal length is 5.2
to 34.99 mm at f/3.82 to 5.1, with a half field of 40.28 to 6.82 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d20 | d23 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3.82 | 40.28 | 18.3932 | 0.5 | 5.417 | 1 | 17.2136 | 0.896969 |
| 2 | 13.5 | 5.92 | not given | 7.6102 | 1.6541 | 0.5 | 1.5933 | 31.1264 | 0.89696 |
| 3 | 34.99 | 5.1 | 6.82 | 0.5 | 17.5777 | 0.5 | 20.1524 | 3.7874 | 0.896993 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.828 | 1.01 | 1.864 / 40.58 | element 1, asphere |
| 2 | 12.114 | 5.9 | air | asphere |
| 3 | infinity | 7 | 1.92286 / 18.9 |  |
| 4 | infinity | 7 | 1.92286 / 18.9 |  |
| 5 | infinity | 0.1 | air |  |
| 6 | 56.037 | 1 | 1.834 / 37.16 | element 2 |
| 7 | 15.676 | 1.69 | 1.80518 / 25.42 | element 3 |
| 8 | 25.772 | d8 | air |  |
| 9 | 18.579 | 2.83 | 1.8061 / 40.88 | element 4, asphere |
| 10 | -67.128 | 0.42 | air |  |
| 11 | 49.021 | 1 | 1.84666 / 23.78 | element 5 |
| 12 | 19.459 | 3.91 | 1.497 / 81.54 | element 6 |
| 13 | -17.736 | d13 | air |  |
| 14 | -13.836 | 1.54 | 1.8061 / 40.88 | element 7, asphere |
| 15 | 9.306 | 0.1 | air |  |
| 16 | 8.652 | 2.3 | 1.80809 / 22.76 | element 8 |
| 17 | -29.054 | 0.5 | air |  |
| 18 | infinity | 0.5 | air | stop |
| 19 | -18.647 | 1 | 1.744 / 44.79 | element 9 |
| 20 | 12.168 | d20 | air |  |
| 21 | 13.985 | 3.11 | 1.497 / 81.54 | element 10, asphere |
| 22 | -6.5 | 1 | 1.80518 / 25.42 | element 11 |
| 23 | -9.513 | d23 | air |  |
| 24 | 138.772 | 2.88 | 1.48749 / 70.24 | element 12, asphere |
| 25 | -7.595 | 1 | 1.7495 / 35.28 | element 13 |
| 26 | -14.566 | d26 | air |  |
| 27 | infinity | 0.8 | 1.5 / 64 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.33E-04 | -1.75E-06 | 9.16E-09 | -1.91E-11 |
| 2 | 0 | 2.28E-04 | 4.09E-08 | -1.48E-08 | 2.12E-10 |
| 9 | 0 | -4.95E-05 | 1.07E-08 | -5.92E-10 | 3.06E-12 |
| 14 | 0 | 1.94E-04 | -4.86E-06 | 3.7E-07 | -1.71E-08 |
| 21 | 0 | -3.21E-04 | 1.03E-06 | 2.34E-07 | -7.55E-09 |
| 24 | 0 | 1.13E-04 | 2.21E-06 | -1.12E-07 | 2.76E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 34.99 | mm | 0.14 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
