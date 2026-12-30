# Zoom lens, 13 elements, 4.76 to 97.62 mm, f/1.67 to 3.2

- lens: US9069155B2/example-2
- source: US9069155B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.76 to 97.62
- f_number: 1.67 to 3.2
- half_field_deg: 32.8 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 4.76 to 97.62 mm at f/1.67 to 3.2, with a
half field of 32.8 to 1.75 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 1.67 | 32.8 | 0.85 | 26.89 | 7.04 | 9.72 |
| 2 | 97.62 | 3.2 | 1.75 | 26.36 | 1.38 | 13.72 | 3.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.8388 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 31.4544 | 5.61 | 1.497 / 81.5 | element 2 |
| 3 | 292.1642 | 0.1 | air |  |
| 4 | 33.683 | 3.7 | 1.713 / 53.9 | element 3 |
| 5 | 92.9498 | 0.1 | air |  |
| 6 | 33.7803 | 3.05 | 1.72916 / 54.7 | element 4 |
| 7 | 65.5387 | d7 | air |  |
| 8 | 57.4195 | 0.6 | 1.90366 / 31.3 | element 5 |
| 9 | 5.6798 | 3.2 | air |  |
| 10 | -23.7477 | 0.6 | 1.883 / 40.8 | element 6 |
| 11 | 9.0107 | 3.41 | 1.8081 / 22.8 | element 7 |
| 12 | -16.951 | 0.1 | air |  |
| 13 | 55.2091 | 0.9 | 1.50957 / 56.4 | element 8, asphere |
| 14 | 29.0562 | d14 | air | asphere |
| 15 | infinity | 1.4 | air | stop |
| 16 | 9.9395 | 3.2 | 1.80348 / 40.5 | element 9, asphere |
| 17 | 38.8896 | 0.22 | air | asphere |
| 18 | 10.1342 | 0.6 | 1.94595 / 18 | element 10 |
| 19 | 7.0396 | d19 | air |  |
| 20 | 26.0411 | 3.2 | 1.48749 / 70.2 | element 11 |
| 21 | -12.2766 | 0.3 | air |  |
| 22 | -9.8181 | 0.55 | 1.84666 / 23.8 | element 12 |
| 23 | -22.142 | 0.1 | air |  |
| 24 | 226.5453 | 1.95 | 1.62299 / 58.2 | element 13 |
| 25 | -13.6112 | d25 | air |  |
| 26 | infinity | 1.61 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.36 | air |  |
| 28 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.2009596 | -2.7107783E-03 | 3.9159691E-04 | 1.5512455E-05 | -2.2619776E-06 | -1.0179475E-06 | -2.3654085E-07 | -1.9141701E-09 |
| 14 | 0.1134285 | -2.7685411E-03 | 1.0806443E-04 | 9.3411521E-06 | -1.4593893E-06 | -9.9908776E-07 | -3.2655453E-07 | -4.3774085E-08 |
| 16 | 0.0851113 | -2.5129274E-04 | 1.5787769E-05 | 1.7228167E-05 | -2.6507071E-06 | -6.9638706E-07 | 1.5772678E-08 | 2.4457934E-08 |
| 17 | 0.0317813 | -3.4678133E-04 | 2.079935E-04 | -2.0626917E-06 | -1.7027907E-06 | -5.2190254E-07 | -5.6788608E-08 | 3.4739103E-08 |

| surface | A10 |
|---|---|
| 13 | 2.1744553E-08 |
| 14 | 2.7628432E-08 |
| 16 | -2.4367567E-09 |
| 17 | -2.8254207E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 97.62 | mm | 0.39 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
