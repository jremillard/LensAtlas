# Zoom lens, 6 elements, 8.14 to 23.52 mm, f/2.88 to 5.53

- lens: US7656590B2/example-10
- source: US7656590B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 8.14 to 23.52
- f_number: 2.88 to 5.53
- half_field_deg: 32.225 to 10.965
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus". It has 6
elements and 7 aspheric surfaces. The focal length is 8.14 to 23.52 mm at f/2.88 to 5.53, with a
half field of 32.225 to 10.965 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 8.14 | 2.88 | 32.225 | 13.36 | 1.58 | 2.33 | 4.38 |
| 2 | 10.42 | 3.3 | 24.575 | 9.92 | 4.13 | 2.29 | 3.81 |
| 3 | 13.37 | 3.83 | 18.985 | 7.08 | 6.12 | 3.1 | 3.41 |
| 4 | 18.09 | 4.63 | 14.09 | 4.25 | 8.16 | 4.91 | 3.21 |
| 5 | 23.52 | 5.53 | 10.965 | 2.28 | 10.54 | 6.6 | 3.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.992 | 0.7 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 13.949 | 0.7 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 37.831 | d3 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 5.607 | 1.58 | 1.7432 / 49.34 | element 3, asphere |
| 6 | -32.147 | 0.15 | air | asphere |
| 7 | 8.542 | 1.77 | 1.92286 / 18.9 | element 4 |
| 8 | 3.77 | d8 | air |  |
| 9 | 80 | 0.8 | 1.52542 / 55.78 | element 5 |
| 10 | 22.579 | d10 | air | asphere |
| 11 | 195.714 | 2.22 | 1.7432 / 49.34 | element 6 |
| 12 | -11.538 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.208 | 1.45834E-05 | 9.31907E-06 | -2.35085E-07 | 2.17381E-09 |
| 2 | -3.058 | -9.88721E-05 | 2.22517E-05 | -4.94745E-07 | 0 |
| 3 | 0 | -2.95854E-05 | 1.64938E-05 | -4.19469E-07 | 4.62753E-09 |
| 5 | -1.749 | 6.63921E-04 | -1.17196E-05 | -1.16625E-06 | 3.08705E-08 |
| 6 | 0 | 3.37846E-04 | -2.69871E-05 | 0 | 0 |
| 10 | 0 | 6.52998E-05 | 3.66885E-07 | -4.92201E-07 | 1.40308E-08 |
| 12 | -5.146 | -2.75156E-04 | 1.08356E-06 | 4.53615E-08 | -5.01467E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 10.42 | mm | 0.0417 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 13.37 | mm | 0.0535 | printed | lens table of Example 10 in text.md |
| f_4 | focal length | position 4 | 18.09 | mm | 0.0724 | printed | lens table of Example 10 in text.md |
| f_5 | focal length | position 5 | 23.52 | mm | 0.0941 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.01 | mm | 0.024 | printed | lens table of Example 10 in text.md |
| ih_1 | image height of the chief ray, magnitude | 32.225 deg, position 1 | 4.55 | mm | 0.091 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
