# Zoom lens, 11 elements, 6.87 to 19.57 mm, f/4.04 to 5.63

- lens: US8405914B2/example-4
- source: US8405914B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.87 to 19.57
- f_number: 4.04 to 5.63
- half_field_deg: 30.6 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 8 aspheric surfaces. The focal length is 6.87 to 19.57 mm at f/4.04 to 5.63,
with a half field of 30.6 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.87 | 4.04 | 30.6 | 0.45 | 6.387 | 4.605 | 2.084 | 2.76 | 0.608373 |
| 2 | 11.5 | 4.77 | 19.4 | 3.26 | 3.577 | 2.669 | 2.893 | 3.887 | 0.681462 |
| 3 | 19.57 | 5.63 | 11.7 | 5.537 | 1.3 | 0.5 | 4.057 | 4.892 | 0.898241 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.294 | 0.6 | 2.1435 / 17.8 | element 1 |
| 2 | 14.737 | 1.38 | air |  |
| 3 | infinity | 7.24 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 11.73 | 2.12 | 1.80139 / 45.4 | element 2, asphere |
| 6 | -40.551 | d6 | air | asphere |
| 7 | -37.715 | 0.5 | 1.90366 / 31.3 | element 3 |
| 8 | 7.535 | 1.13 | air |  |
| 9 | -24.873 | 0.5 | 1.72916 / 54.7 | element 4 |
| 10 | 9.249 | 1 | 2.1435 / 17.8 | element 5 |
| 11 | 32.789 | d11 | air |  |
| 12 | infinity | 0.2 | air | stop |
| 13 | 8.805 | 0.9 | 1.80892 / 40.5 | element 6, asphere |
| 14 | 16.182 | d14 | air |  |
| 15 | 6.932 | 1.29 | 1.58313 / 59.4 | element 7, asphere |
| 16 | 2909.424 | 1.65 | air |  |
| 17 | 9.206 | 0.51 | 1.90366 / 31.3 | element 8 |
| 18 | 3.827 | 2 | 1.497 / 81.6 | element 9 |
| 19 | -15.871 | d19 | air |  |
| 20 | -123.033 | 1.23 | 1.607 / 27 | element 10, asphere |
| 21 | 9.107 | d21 | air | asphere |
| 22 | 13.63 | 1.59 | 1.53048 / 55.7 | element 11, asphere |
| 23 | 16.844 | 2.93 | air | asphere |
| 24 | infinity | 0.84 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.08007E-04 | -5.8797E-06 | 5.77649E-07 | -2.94665E-08 | 3.70983E-10 |
| 6 | 0 | -3.56499E-05 | -6.87056E-06 | 9.18136E-07 | -5.49404E-08 | 9.83355E-10 |
| 13 | 0 | -1.82051E-04 | -2.67038E-06 | 4.23975E-07 | -6.606E-08 | -4.76967E-08 |
| 15 | 0 | -2.49413E-04 | 4.70675E-07 | -4.82434E-07 | 6.48394E-08 | -4.76967E-08 |
| 20 | 0 | -1.59508E-03 | 1.78728E-05 | -5.53224E-06 | 1.77901E-06 | -4.76967E-08 |
| 21 | 0 | -7.20235E-04 | 5.98285E-05 | -1.60392E-05 | 1.92352E-06 | -4.76967E-08 |
| 22 | 0 | -1.57926E-03 | 3.74602E-04 | -3.42983E-05 | 1.77168E-06 | -4.76967E-08 |
| 23 | 0 | -4.23329E-03 | 4.63625E-04 | -3.61759E-05 | 1.68228E-06 | -4.32667E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.87 | mm | 0.0275 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 19.57 | mm | 0.0783 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 19.8035). The
  patent means something else, or the number was misread.
