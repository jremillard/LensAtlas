# Zoom lens, 17 elements, 16.149 to 31.839 mm, f/2

- lens: US11187880B2/example-1
- source: US11187880B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.149 to 31.839
- f_number: 2
- half_field_deg: 41.33 to 24.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image pickup optical device, and
digital apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 16.149 to 31.839
mm at f/2, with a half field of 41.33 to 24.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.149 | 2 | 41.326 | 0.788 | 10.743 | 21.517 | 3.282 | 5.996 |
| 2 | 22.712 | 2 | 32.014 | 12.535 | 5.003 | 10.404 | 8.967 | 7.16 |
| 3 | 31.839 | 2 | 24.036 | 24.97 | 1.313 | 2.709 | 15.214 | 10.411 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.035 | 9.797 | 1.5168 / 64.2 | element 1 |
| 2 | 43981.585 | d2 | air |  |
| 3 | 247.707 | 2.757 | 1.66672 / 48.32 | element 2 |
| 4 | 20.973 | 10.381 | air |  |
| 5 | 656.496 | 2.626 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 58.066 | 7.479 | air | asphere |
| 7 | -34.706 | 1.72 | 1.497 / 81.61 | element 4 |
| 8 | 131.474 | 4.834 | 2.001 / 29.13 | element 5 |
| 9 | -170.678 | d9 | air |  |
| 10 | 81.006 | 1.72 | 1.59349 / 67 | element 6 |
| 11 | 44.945 | 4.096 | 1.90366 / 31.31 | element 7 |
| 12 | 102.747 | d12 | air |  |
| 13 | 163.413 | 3.552 | 1.58313 / 59.38 | element 8, asphere |
| 14 | -136.726 | 4.239 | air | asphere |
| 15 | infinity | 3.422 | air | stop |
| 16 | -196.202 | 2.101 | 1.72342 / 37.99 | element 9 |
| 17 | 56.94 | 10.414 | 1.59282 / 68.62 | element 10 |
| 18 | -61.456 | 0.263 | air |  |
| 19 | 130.807 | 11.188 | 1.497 / 81.61 | element 11 |
| 20 | -38.205 | 0.263 | air |  |
| 21 | 64.502 | 2.101 | 1.738 / 32.26 | element 12 |
| 22 | 21.084 | 11.678 | 1.59282 / 68.62 | element 13 |
| 23 | 320.002 | d23 | air |  |
| 24 | 217.453 | 1.26 | 1.762 / 40.1 | element 14 |
| 25 | 16.433 | 4.062 | 1.84666 / 23.78 | element 15 |
| 26 | 25.892 | d26 | air |  |
| 27 | 27.994 | 10.461 | 1.497 / 81.61 | element 16 |
| 28 | -36.756 | 0.815 | air |  |
| 29 | -120.666 | 1.969 | 1.8086 / 40.42 | element 17, asphere |
| 30 | infinity | 19.841 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 3.5199E-05 | -1.1916E-07 | 3.4064E-10 | -6.6773E-13 | 4.5909E-16 |
| 6 | 0 | 2.9989E-05 | -1.3123E-07 | 3.6001E-10 | -8.8214E-13 | 7.2946E-16 |
| 13 | 0 | -5.7889E-06 | -6.6072E-09 | 2.6841E-11 | -3.4023E-14 | 0 |
| 14 | 0 | 4.3155E-06 | 2.2768E-10 | 2.3434E-11 | 0 | 0 |
| 29 | 0 | -3.2438E-05 | 9.3786E-08 | -7.9706E-11 | -2.0838E-13 | 0 |
| 30 | 0 | -2.4917E-05 | 1.0185E-07 | -7.8851E-11 | -1.5816E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.149 | mm | 0.0646 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.853 | mm | 0.151 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 22.712 | mm | 0.0908 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.853 | mm | 0.151 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 31.839 | mm | 0.127 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.853 | mm | 0.151 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 19.8425),
  `bf_2` (calculated 19.8429), `bf_3` (calculated 19.8445). The patent means something else, or the
  number was misread.
