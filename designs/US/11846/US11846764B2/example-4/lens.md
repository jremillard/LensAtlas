# Zoom lens, 16 elements, 33.61 to 64.071 mm, f/2

- lens: US11846764B2/example-4
- source: US11846764B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.61 to 64.071
- f_number: 2
- half_field_deg: 22.9 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens, imaging optical device, and digital
apparatus". It has 16 elements and 4 aspheric surfaces. The focal length is 33.61 to 64.071 mm at
f/2, with a half field of 22.9 to 12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.61 | 2 | 22.904 | 4.889 | 17.077 | 26.204 | 3.282 | 15.499 |
| 2 | 45.951 | 2 | 17.172 | 22.111 | 9.097 | 14.47 | 5.852 | 15.422 |
| 3 | 64.071 | 2 | 12.496 | 34.59 | 2.873 | 1.961 | 8.456 | 19.071 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.991 | 8.619 | 1.62041 / 60.34 | element 1 |
| 2 | -1158.126 | d2 | air |  |
| 3 | 889.021 | 2.101 | 1.834 / 37.16 | element 2 |
| 4 | 36.824 | 7.223 | air |  |
| 5 | -131.793 | 1.851 | 1.70154 / 41.24 | element 3 |
| 6 | 38.515 | 5.237 | 2.001 / 29.13 | element 4 |
| 7 | 129.524 | d7 | air |  |
| 8 | 96.125 | 1.851 | 1.48749 / 70.44 | element 5 |
| 9 | 43.805 | 4.794 | 1.84666 / 23.78 | element 6 |
| 10 | 161.329 | d10 | air |  |
| 11 | 91.643 | 4.894 | 1.58313 / 59.46 | element 7, asphere |
| 12 | -353.919 | 3.757 | air | asphere |
| 13 | infinity | 6.423 | air | stop |
| 14 | -52.187 | 1.969 | 1.72825 / 28.32 | element 8 |
| 15 | 119.326 | 8.84 | 1.497 / 81.61 | element 9 |
| 16 | -56.373 | 0.197 | air |  |
| 17 | 136.023 | 9.582 | 1.59282 / 68.62 | element 10 |
| 18 | -57.624 | 0.197 | air |  |
| 19 | 47.308 | 2.101 | 1.834 / 37.16 | element 11 |
| 20 | 25.599 | 13.117 | 1.59282 / 68.62 | element 12 |
| 21 | -275.086 | d21 | air |  |
| 22 | 97.414 | 1.707 | 1.6935 / 53.2 | element 13, asphere |
| 23 | 24.661 | d23 | air | asphere |
| 24 | 68.746 | 6.339 | 1.95375 / 32.32 | element 14 |
| 25 | -62.637 | 1.503 | air |  |
| 26 | -81.643 | 1.589 | 1.6727 / 32.17 | element 15 |
| 27 | 25.034 | 5.318 | 1.91082 / 35.25 | element 16 |
| 28 | 55.154 | 23.665 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.2417E-06 | -5.0207E-09 | -1.318E-11 | -1.1676E-14 |
| 12 | 0 | 2.4469E-06 | -3.4189E-09 | -1.764E-11 | 0 |
| 22 | 0 | -4.7516E-06 | 7.5805E-09 | -3.3917E-11 | 5.2583E-14 |
| 23 | 0 | -5.9451E-06 | 5.7516E-10 | -4.1954E-11 | 8.3172E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.61 | mm | 0.134 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.665 | mm | 0.0947 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 45.951 | mm | 0.184 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.665 | mm | 0.0947 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 64.071 | mm | 0.256 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.665 | mm | 0.0947 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
