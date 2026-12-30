# Zoom lens, 13 elements, 11.2 to 22.497 mm, f/3.58 to 4.61

- lens: US9019620B2/example-3
- source: US9019620B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.2 to 22.497
- f_number: 3.58 to 4.61
- half_field_deg: 51.73 to 32.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image sensing optical device and
digital appliance". It has 13 elements and 6 aspheric surfaces. The focal length is 11.2 to 22.497
mm at f/3.58 to 4.61, with a half field of 51.73 to 32.26 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 11.2 | 3.58 | 51.735 | 22.727 | 5.582 | 2 | 14.831365 |
| 2 | 16.849 | 4.095 | 40.124 | 9.308 | 4.09 | 3.492 | 19.360841 |
| 3 | 22.497 | 4.61 | 32.26 | 2.942 | 2.998 | 4.584 | 23.874387 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.305 | 2 | 1.72916 / 54.67 | element 1 |
| 2 | 17.521 | 5.683 | air |  |
| 3 | 47.338 | 1.7 | 1.68893 / 31.08 | element 2, asphere |
| 4 | 14.743 | 9.761 | air | asphere |
| 5 | 23.672 | 4.657 | 1.8061 / 33.27 | element 3 |
| 6 | 371.629 | 3.323 | air |  |
| 7 | -36.53 | 1.3 | 1.497 / 81.61 | element 4 |
| 8 | 33.346 | d8 | air |  |
| 9 | infinity | 1.136 | air | stop |
| 10 | 37.754 | 1.354 | 1.72916 / 54.67 | element 5 |
| 11 | 934.34 | 0.126 | air |  |
| 12 | 16.336 | 1.43 | 1.56732 / 42.84 | element 6 |
| 13 | 29.85 | 1.504 | air |  |
| 14 | 15.376 | 1.529 | 1.91082 / 35.25 | element 7 |
| 15 | 8.622 | 0.01 | 1.514 / 42.84 | element 8 |
| 16 | 8.622 | 2.723 | 1.497 / 81.61 | element 9 |
| 17 | 42.502 | d17 | air |  |
| 18 | 21.54 | 3.766 | 1.51633 / 64.06 | element 10, asphere |
| 19 | -27.238 | d19 | air | asphere |
| 20 | -81.427 | 0.7 | 1.91082 / 35.25 | element 11 |
| 21 | 9.677 | 2.994 | 1.497 / 81.61 | element 12 |
| 22 | 49.69 | 2.212 | air |  |
| 23 | 74.692 | 2.188 | 1.68893 / 31.08 | element 13, asphere |
| 24 | -43.698 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.4461E-04 | -9.3769E-07 | 3.1344E-09 | -4.181E-12 | 0 |
| 4 | 0 | 1.2631E-04 | -5.6614E-07 | -6.8459E-09 | 5.935E-11 | -1.6255E-13 |
| 18 | 0 | -3.2174E-05 | -2.0885E-06 | 5.9134E-08 | -9.9951E-10 | 0 |
| 19 | 0 | 2.3541E-05 | -2.6189E-06 | 5.672E-08 | -9.4843E-10 | 0 |
| 23 | 0 | 6.5771E-05 | -2.0583E-07 | 9.0618E-09 | -2.9595E-11 | 0 |
| 24 | 0 | 5.2237E-05 | -3.8179E-08 | 3.2427E-09 | 2.0012E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.832 | mm | 0.0593 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.849 | mm | 0.0674 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 22.497 | mm | 0.09 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
