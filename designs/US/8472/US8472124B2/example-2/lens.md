# Zoom lens, 9 elements, 4.799 to 23.984 mm, f/2.73 to 5.99

- lens: US8472124B2/example-2
- source: US8472124B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.799 to 23.984
- f_number: 2.73 to 5.99
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 9 elements and 9 aspheric surfaces. The focal length
is 4.799 to 23.984 mm at f/2.73 to 5.99. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7988 | 2.7257 | not given | 0.4 | 7.72257 | 2.19978 | 3.16762 |
| 2 | 11.5319 | 4.1237 | not given | 5.03451 | 3.34284 | 8.52062 | 1.20283 |
| 3 | 23.984 | 5.9893 | not given | 8.33503 | 0.7 | 14.57717 | 1.4846 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.326 | 0.1 | 1.71003 / 14.57 | element 1, asphere |
| 2 | 15.3389 | 2.3 | 1.53071 / 55.69 | element 2, asphere |
| 3 | -77.2144 | d3 | air | asphere |
| 4 | -72.4395 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 5.5442 | 2 | air |  |
| 6 | -25.0712 | 0.5 | 1.71003 / 14.57 | element 4, asphere |
| 7 | -8.9406 | 0.8 | 1.53071 / 55.69 | element 5, asphere |
| 8 | -52.27 | d8 | air | asphere |
| 9 | infinity | -0.3 | air | stop |
| 10 | 3.9529 | 1.8 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -9.9056 | 0.1 | air | asphere |
| 12 | 4.6792 | 1 | 1.6968 / 55.53 | element 7 |
| 13 | 6.9776 | 0.3 | 1.8081 / 22.76 | element 8 |
| 14 | 2.5747 | d14 | air |  |
| 15 | -20.6417 | 1.5 | 1.53071 / 55.69 | element 9 |
| 16 | -8.069 | d16 | air | asphere |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5494 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.3579E-04 | -3.3957E-06 | 4.7189E-08 | 0 |
| 2 | 0 | 1.2704E-04 | -1.7806E-06 | -4.5828E-10 | 0 |
| 3 | 0 | 1.7059E-04 | -5.5615E-06 | 1.0432E-07 | 0 |
| 6 | 38.4082 | -1.5821E-03 | -4.9587E-05 | 8.2596E-06 | -1.9467E-08 |
| 7 | 0 | -1.2464E-03 | -3.9906E-05 | 3.4685E-06 | 0 |
| 8 | 0 | -2.3783E-03 | -4.5751E-05 | 1.2255E-05 | -3.3359E-07 |
| 10 | -0.1223 | -2.2778E-03 | -6.4175E-05 | 3.0664E-06 | -2.2602E-06 |
| 11 | -6.066 | 6.6462E-06 | 1.9775E-05 | -1.8356E-05 | 0 |
| 16 | 0 | 1.359E-03 | -8.5617E-05 | 1.8495E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7988 | mm | 0.0192 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.5319 | mm | 0.0461 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 23.984 | mm | 0.0959 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
