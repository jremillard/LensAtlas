# Zoom lens, 8 elements, 6.61 to 31.74 mm, f/3.6 to 6.02

- lens: US8049970B2/example-2
- source: US8049970B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 31.74
- f_number: 3.6 to 6.02
- half_field_deg: 31.45 to 6.725
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olmpus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.61 to
31.74 mm at f/3.6 to 6.02, with a half field of 31.45 to 6.725 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.61 | 3.6 | 31.45 | 1.26 | 12.51 | 4.42 | 2.69 |
| 2 | 14.38 | 4.46 | 14.72 | 7.82 | 5.36 | 6.52 | 4.42 |
| 3 | 31.74 | 6.02 | 6.725 | 13.73 | 1.54 | 14.1 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.824 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 14.601 | 2.82 | 1.72916 / 54.68 | element 2 |
| 3 | 414.79 | d3 | air |  |
| 4 | -19.623 | 0.9 | 1.80495 / 40.9 | element 3, asphere |
| 5 | 5.406 | 1.71 | air | asphere |
| 6 | 8.975 | 2.07 | 1.92286 / 18.9 | element 4 |
| 7 | 20.246 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 5.364 | 2.57 | 1.58313 / 59.38 | element 5, asphere |
| 10 | -16.396 | 0.1 | air | asphere |
| 11 | 8.877 | 2.16 | 1.72916 / 54.68 | element 6 |
| 12 | -5.099 | 0.4 | 1.801 / 34.97 | element 7 |
| 13 | 4.24 | d13 | air |  |
| 14 | 11.188 | 2.14 | 1.52542 / 55.78 | element 8, asphere |
| 15 | -171.452 | d15 | air |  |
| 16 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.089 | 8.04207E-04 | -2.03534E-05 | 2.82387E-07 | -1.69194E-09 |
| 5 | -0.329 | 4.28184E-04 | 2.10097E-05 | -1.65174E-06 | 1.28854E-08 |
| 9 | -0.166 | -2.03573E-04 | 4.18417E-05 | 3.69979E-06 | 0 |
| 10 | 0 | 9.35195E-04 | 6.75272E-05 | 5.3041E-06 | 3.12395E-08 |
| 14 | -1.49 | 5.63156E-05 | 1.24846E-05 | -1.047E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.38 | mm | 0.0575 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31.74 | mm | 0.127 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A10: the text prints three values for the five aspheric surfaces and does not show which two are
  blank. They are taken for surfaces 4, 5 and 10, which gives the sharpest image.
