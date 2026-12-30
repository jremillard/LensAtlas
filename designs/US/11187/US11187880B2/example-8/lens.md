# Zoom lens, 17 elements, 13.523 to 31.84 mm, f/2.2

- lens: US11187880B2/example-8
- source: US11187880B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.523 to 31.84
- f_number: 2.2
- half_field_deg: 46.4 to 24.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image pickup optical device, and
digital apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 13.523 to 31.84
mm at f/2.2, with a half field of 46.4 to 24.04 degrees. The table gives 3 positions.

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
| 1 | 13.523 | 2.2 | 46.399 | 0.788 | 30.779 | 17.101 | 3.282 | 4.135 |
| 2 | 20.745 | 2.2 | 34.392 | 15.133 | 11.625 | 8.943 | 10.208 | 5.848 |
| 3 | 31.84 | 2.2 | 24.036 | 35.569 | 1.407 | 2.48 | 18.177 | 9.679 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.067 | 6.789 | 1.62041 / 60.34 | element 1 |
| 2 | 215.454 | d2 | air |  |
| 3 | 116.796 | 3.02 | 1.834 / 37.16 | element 2 |
| 4 | 25.496 | 11.616 | air |  |
| 5 | 131.299 | 2.626 | 1.5827 / 59.34 | element 3, asphere |
| 6 | 31.107 | 9.581 | air | asphere |
| 7 | -53.65 | 1.983 | 1.497 / 81.61 | element 4 |
| 8 | 61.216 | 5.271 | 2.001 / 29.13 | element 5 |
| 9 | -1312.991 | d9 | air |  |
| 10 | 68.173 | 1.733 | 1.59349 / 67 | element 6 |
| 11 | 35.55 | 4.652 | 1.69895 / 30.05 | element 7 |
| 12 | 90.896 | d12 | air |  |
| 13 | 99.408 | 4.315 | 1.58313 / 59.46 | element 8, asphere |
| 14 | -157.038 | 3.527 | air | asphere |
| 15 | infinity | 5.649 | air | stop |
| 16 | -67.509 | 1.969 | 1.7495 / 35.33 | element 9 |
| 17 | 73.063 | 9.835 | 1.59282 / 68.62 | element 10 |
| 18 | -58.784 | 0.197 | air |  |
| 19 | 79.687 | 11.48 | 1.497 / 81.61 | element 11 |
| 20 | -50.625 | 0.197 | air |  |
| 21 | 53.062 | 2.101 | 1.8061 / 33.27 | element 12 |
| 22 | 23.587 | 13.086 | 1.59282 / 68.62 | element 13 |
| 23 | -315.551 | d23 | air |  |
| 24 | 313.378 | 1.26 | 1.762 / 40.1 | element 14 |
| 25 | 17.269 | 3.691 | 1.84666 / 23.78 | element 15 |
| 26 | 24.841 | d26 | air |  |
| 27 | 32.472 | 11.544 | 1.497 / 81.61 | element 16 |
| 28 | -28.818 | 0.78 | air |  |
| 29 | -96.742 | 2.232 | 1.8061 / 40.73 | element 17, asphere |
| 30 | -1312.991 | 19.85 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 3.0531E-06 | -1.3636E-08 | 3.7746E-11 | -8.0488E-14 | 6.1887E-17 |
| 6 | 0 | -4.0945E-06 | -2.235E-08 | 4.9643E-11 | -1.4492E-13 | 1.3596E-16 |
| 13 | 0 | -2.6484E-06 | -9.522E-10 | 1.1041E-13 | 4.96E-15 | 0 |
| 14 | 0 | 3.9315E-06 | 3.3168E-11 | 6.2671E-12 | 0 | 0 |
| 29 | 0 | -4.5997E-05 | 3.3884E-08 | 2.7172E-10 | -9.2364E-13 | 0 |
| 30 | 0 | -3.7755E-05 | 6.3789E-08 | 1.2351E-10 | -5.4968E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.523 | mm | 0.0541 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.85 | mm | 0.0794 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 20.745 | mm | 0.083 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.85 | mm | 0.0794 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 31.84 | mm | 0.127 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.85 | mm | 0.0794 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
