# Zoom lens, 13 elements, 4.89 to 105.19 mm, f/1.67 to 3.49

- lens: US9069155B2/example-4
- source: US9069155B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.89 to 105.19
- f_number: 1.67 to 3.49
- half_field_deg: 31.9 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 3 aspheric surfaces. The focal length is 4.89 to 105.19 mm at f/1.67 to 3.49, with a
half field of 31.9 to 1.6 degrees. The table gives 2 positions.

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
| 1 | 4.89 | 1.67 | 31.9 | 0.85 | 25.58 | 8.44 | 9.43 |
| 2 | 105.19 | 3.49 | 1.6 | 25.14 | 1.3 | 15.4 | 2.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.0786 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 30.2459 | 5.36 | 1.60311 / 60.6 | element 2 |
| 3 | 119.8923 | 0.1 | air |  |
| 4 | 47.9775 | 3.75 | 1.497 / 81.5 | element 3 |
| 5 | 322.928 | 0.1 | air |  |
| 6 | 26.8566 | 3.45 | 1.713 / 53.9 | element 4 |
| 7 | 68.4063 | d7 | air |  |
| 8 | 48.7068 | 0.6 | 1.7859 / 44.2 | element 5 |
| 9 | 5.5529 | 3.2 | air |  |
| 10 | -35.1065 | 0.61 | 1.90366 / 31.3 | element 6 |
| 11 | 8.2605 | 2.8 | 1.92286 / 18.9 | element 7 |
| 12 | 108.0292 | 0.1 | air |  |
| 13 | 17.5 | 0.9 | 1.50957 / 56.4 | element 8, asphere |
| 14 | 33.273 | d14 | air | asphere |
| 15 | infinity | 1.4 | air | stop |
| 16 | 9.8318 | 3.1 | 1.80348 / 40.5 | element 9 |
| 17 | 45.4534 | 0.1 | air | asphere |
| 18 | 10.2 | 0.6 | 1.94595 / 18 | element 10 |
| 19 | 7.15 | d19 | air |  |
| 20 | 20.3124 | 2.55 | 1.48749 / 70.2 | element 11 |
| 21 | -15.4923 | 0.4 | air |  |
| 22 | -10.5957 | 0.55 | 1.92286 / 20.9 | element 12 |
| 23 | -15.3145 | 0.1 | air |  |
| 24 | -76.7516 | 1.8 | 1.60311 / 60.6 | element 13 |
| 25 | -16.5776 | d25 | air |  |
| 26 | infinity | 1.61 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.36 | air |  |
| 28 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.2743806 | -4.4459235E-03 | 6.4719476E-04 | 3.4892998E-05 | -3.4316256E-07 | -1.5251442E-06 | -5.3299977E-07 | -6.3261941E-08 |
| 14 | 0.1775194 | -4.3168006E-03 | 3.5886803E-04 | 4.4270413E-05 | -1.1801232E-06 | -1.6299147E-06 | -5.1630544E-07 | -8.0400932E-08 |
| 17 | 0.0047553 | 1.5026084E-05 | 1.3729552E-04 | -6.9058263E-06 | 9.9374046E-07 | -5.5646349E-08 | -3.100618E-09 | 9.8525496E-10 |

| surface | A10 |
|---|---|
| 13 | 2.2036927E-08 |
| 14 | 2.1946874E-08 |
| 17 | -9.6613384E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.89 | mm | 0.0196 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 105.19 | mm | 0.421 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
