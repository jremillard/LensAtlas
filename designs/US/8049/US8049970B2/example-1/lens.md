# Zoom lens, 7 elements, 6.6 to 31.76 mm, f/4.47 to 5.99

- lens: US8049970B2/example-1
- source: US8049970B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 31.76
- f_number: 4.47 to 5.99
- half_field_deg: 31.335 to 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olmpus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.6 to
31.76 mm at f/4.47 to 5.99, with a half field of 31.335 to 6.8 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 4.47 | 31.335 | 1.18 | 12.07 | 4.74 | 3.31 |
| 2 | 14.49 | 5.71 | 14.715 | 7.61 | 5.03 | 8.3 | 4.3 |
| 3 | 31.76 | 5.99 | 6.8 | 17.27 | 0.55 | 9.73 | 3.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.447 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 16.568 | 0.33 | air |  |
| 3 | 19.065 | 3 | 1.72916 / 54.68 | element 2 |
| 4 | -635.214 | d4 | air |  |
| 5 | -27.371 | 1 | 1.883 / 40.76 | element 3, asphere |
| 6 | 5.547 | 1.71 | air | asphere |
| 7 | 10.368 | 2.16 | 1.92286 / 18.9 | element 4 |
| 8 | 32.087 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 4.015 | 2.14 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -20.737 | 0.07 | air | asphere |
| 12 | 6.067 | 1.07 | 1.92286 / 20.88 | element 6 |
| 13 | 3.042 | d13 | air |  |
| 14 | 13.673 | 2.68 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -65.892 | d15 | air |  |
| 16 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.065 | 2.93685E-04 | -1.29521E-05 | 2.63539E-07 | -7.77717E-10 |
| 6 | -0.216 | -2.74527E-04 | 5.81879E-06 | -2.46028E-06 | 7.68048E-08 |
| 10 | -0.052 | -1.29073E-03 | -6.12402E-06 | 1.86699E-06 | 0 |
| 11 | 0 | 7.99142E-04 | 6.5626E-05 | 4.48582E-06 | 6.32654E-08 |
| 14 | -0.88 | 3.32538E-05 | 3.03636E-05 | -2.12591E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.49 | mm | 0.058 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 31.76 | mm | 0.127 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A10: the text prints three values for the five aspheric surfaces and does not show which two are
  blank. They are taken for surfaces 5, 6 and 11, which gives the sharpest image.
