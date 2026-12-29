# Zoom lens, 13 elements, 6.6 to 38.1 mm, f/2.93 to 3.72

- lens: US6400515B1/example-1-lens-table-2
- source: US6400515B1
- example: Example 1 lens table 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 38.1
- f_number: 2.93 to 3.72
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system, image taking apparatus, and
method for converting frame-format in a taking optical system". It has 13 elements and 5 aspheric
surfaces. The focal length is 6.6 to 38.1 mm at f/2.93 to 3.72. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 2.93 | not given | 0.5 | 14.831 | 4.732 | 0.4 | 3.300406 |
| 2 | 15.5 | 3.24 | not given | 8.755 | 6.576 | 2.453 | 2.679 | 3.309472 |
| 3 | 38.1 | 3.72 | not given | 14.831 | 0.5 | 0.2 | 4.932 | 3.287775 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.361 | 0.8 | 1.8335 / 21 | element 1 |
| 2 | 25.444 | 3.932 | 1.48749 / 70.44 | element 2 |
| 3 | -92.731 | 0.1 | air |  |
| 4 | 18.735 | 1.976 | 1.65364 / 55.78 | element 3 |
| 5 | 35.205 | d5 | air |  |
| 6 | 49.39 | 0.75 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 7.17 | 4.459 | air | asphere |
| 8 | -9.753 | 0.7 | 1.48749 / 70.44 | element 5 |
| 9 | 12.601 | 1.268 | 1.8335 / 21 | element 6 |
| 10 | 57.77 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 15.739 | 1.546 | 1.7545 / 51.57 | element 7 |
| 13 | -113.832 | 1 | 1.84666 / 23.82 | element 8 |
| 14 | 41.438 | d14 | air | asphere |
| 15 | 6.813 | 3.315 | 1.63237 / 48.67 | element 9 |
| 16 | -34.984 | 1.181 | air |  |
| 17 | -49.645 | 1 | 1.84666 / 23.82 | element 10, asphere |
| 18 | 9.148 | 1.869 | air | asphere |
| 19 | 11.635 | 2.378 | 1.54012 / 63.99 | element 11 |
| 20 | -15.552 | d20 | air |  |
| 21 | 71.678 | 0.8 | 1.7545 / 51.57 | element 12 |
| 22 | 6.056 | 0.121 | air |  |
| 23 | 6.248 | 2.244 | 1.57058 / 39.32 | element 13 |
| 24 | 33.647 | 1 | air |  |
| 25 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.6307E-05 | 2.4482E-06 | -3.0163E-08 | 0 |
| 7 | 0 | -9.2198E-06 | 2.472E-06 | 2.245E-07 | 0 |
| 14 | 0 | 3.0309E-05 | 2.78E-06 | -2.9431E-07 | 1.1555E-08 |
| 17 | 0 | -4.7983E-04 | 3.4008E-06 | -1.5789E-07 | 0 |
| 18 | 0 | 4.9212E-04 | 1.6988E-05 | 5.0803E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 15.5 | mm | 0.062 | printed | lens table of Example 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 38.1 | mm | 0.152 | printed | lens table of Example 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
