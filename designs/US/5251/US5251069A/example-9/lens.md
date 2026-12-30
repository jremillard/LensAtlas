# Zoom lens, 12 elements, 8 to 48 mm, f/1.6

- lens: US5251069A/example-9
- source: US5251069A
- example: Example 9, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 48
- f_number: 1.6
- half_field_deg: 26.9 to 4.7
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Imaging lens system". It has 12 elements and
2 aspheric surfaces. The focal length is 8 to 48 mm at f/1.6, with a half field of 26.9 to 4.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.22 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 1.6 | 26.9 | 1 | 29.08 | 1 | 4.047449 |
| 2 | 20 | 1.6 | 11.2 | 18.15 | 2.42 | 10.51 | 4.048367 |
| 3 | 48 | 1.6 | 4.7 | 28.09 | 1.99 | 1 | 4.046287 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.224 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 36.696 | 7 | 1.62041 / 60.3 | element 2 |
| 3 | -824.046 | 0.1 | air |  |
| 4 | 29.356 | 4.7 | 1.6583 / 57.3 | element 3 |
| 5 | 63.288 | d5 | air |  |
| 6 | 62.941 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 8.965 | 4.06 | air |  |
| 8 | -37.332 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 26.689 | 0 | air |  |
| 10 | 16.973 | 2.8 | 1.80518 / 25.4 | element 6 |
| 11 | 4316.651 | d11 | air |  |
| 12 | -15.738 | 2 | 1.80518 / 25.4 | element 7 |
| 13 | -21.661 | d13 | air |  |
| 14 | 23.378 | 3 | 1.804 / 46.6 | element 8 |
| 15 | -36.426 | 9.59 | air |  |
| 16 | -9.856 | 1 | 1.80518 / 25.4 | element 9 |
| 17 | 63.901 | 0 | air |  |
| 18 | 39.059 | 3 | 1.7725 / 49.6 | element 10 |
| 19 | -18.435 | 0.92 | air |  |
| 20 | 17.066 | 3 | 1.6968 / 55.5 | element 11 |
| 21 | -876.505 | 10.7 | air |  |
| 22 | 10.515 | 2 | 1.49176 / 57.4 | element 12, asphere |
| 23 | 14.299 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | -1.1902 | -3.4344375E-04 | -2.1543063E-05 | 8.7141406E-08 | -4.7653125E-08 |
| 23 | 2.0351 | -3.9248625E-04 | 1.6765094E-05 | -3.6826641E-06 | 4.7951758E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
