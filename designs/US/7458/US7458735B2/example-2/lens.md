# Zoom lens, 12 elements, 7.99 to 45.212 mm, f/3.77 to 5.2

- lens: US7458735B2/example-2
- source: US7458735B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.99 to 45.212
- f_number: 3.77 to 5.2
- half_field_deg: 30.68 to 5.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking lens unit". It has
12 elements and 6 aspheric surfaces. The focal length is 7.99 to 45.212 mm at f/3.77 to 5.2, with a
half field of 30.68 to 5.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 7.99 | 3.77 | 30.68 | 0.649 | 11.166 | 0.8 | 1.034352 |
| 2 | 19.18 | 5.09 | 12.84 | 7.284 | 6.008 | 9.075 | 1.06603 |
| 3 | 45.212 | 5.2 | 5.49 | 14.915 | 0.95 | 9.769 | 1.072508 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.775 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 20.558 | 2.45 | air |  |
| 3 | infinity | 14 | 1.883 / 40.8 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 36.725 | 1.91 | 1.63854 / 55.5 | element 2 |
| 6 | -42.803 | 0.1 | air |  |
| 7 | 21.43 | 1.657 | 1.497 / 81.6 | element 3 |
| 8 | 286.719 | d8 | air |  |
| 9 | -382.266 | 0.8 | 1.7725 / 49.8 | element 4 |
| 10 | 7.035 | 2 | air | asphere |
| 11 | -7.645 | 0.7 | 1.5168 / 64.2 | element 5 |
| 12 | 12.557 | 1.502 | 1.84666 / 23.8 | element 6 |
| 13 | -59.208 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 7.807 | 2.332 | 1.58913 / 61.3 | element 7, asphere |
| 16 | -8.642 | 0.7 | 1.835 / 43 | element 8 |
| 17 | -24.972 | 5.77 | air |  |
| 18 | 9.133 | 3.44 | 1.48749 / 70.4 | element 9 |
| 19 | -5.326 | 0.7 | 1.8061 / 33.3 | element 10 |
| 20 | 54.405 | 4.24 | air |  |
| 21 | -15.211 | 2.803 | 1.607 / 27 | element 11, asphere |
| 22 | -18.73 | d22 | air | asphere |
| 23 | 19.006 | 2.65 | 1.53048 / 55.7 | element 12, asphere |
| 24 | 467.395 | 3.47 | air | asphere |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -6.77992E-05 | 9.60588E-07 | 4.13441E-08 | -4.62627E-09 |
| 15 | 0 | -1.29121E-04 | 9.18473E-07 | -7.2781E-08 | 3.0674E-09 |
| 21 | 0 | -1.39665E-03 | 1.32784E-05 | 1.22729E-06 | 2.16702E-08 |
| 22 | 0 | -9.70325E-04 | 1.64975E-05 | 3.44137E-08 | 1.71822E-08 |
| 23 | 0 | -3.77574E-05 | 8.90186E-06 | -1.92777E-06 | 4.71924E-08 |
| 24 | 0 | 2.99131E-04 | 1.06399E-05 | -2.72717E-06 | 6.27614E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.99 | mm | 0.032 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 19.18 | mm | 0.0767 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 45.212 | mm | 0.181 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
