# Zoom lens, 7 elements, 6.771 to 25.409 mm, f/3.6 to 5.45

- lens: US8520135B2/example-3
- source: US8520135B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.771 to 25.409
- f_number: 3.6 to 5.45
- half_field_deg: 32.8 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 7 elements and 10 aspheric surfaces. The focal
length is 6.771 to 25.409 mm at f/3.6 to 5.45, with a half field of 32.8 to 8.2 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.77084 | 3.6 | 32.8 | 0.46811 | 10.58492 | 3.53462 | 3.65428 |
| 2 | 12.45173 | 4.595 | 16.4 | 3.55999 | 6.65979 | 8.16389 | 3.11734 |
| 3 | 25.40909 | 5.4487 | 8.2 | 6.8473 | 0.80013 | 11.69102 | 5.65619 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.4189 | 2.2423 | 1.497 / 81.54 | element 1, asphere |
| 2 | -49.9548 | d2 | air | asphere |
| 3 | -40.0473 | 0.7 | 1.52542 / 50.5 | element 2, asphere |
| 4 | 7.1803 | 1.3239 | air | asphere |
| 5 | -129.9255 | 0.5752 | 1.63494 / 23.22 | element 3, asphere |
| 6 | -19.3026 | 0.8 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 16.3014 | d7 | air | asphere |
| 8 | infinity | -0.1 | air | stop |
| 9 | 4.4912 | 1.9 | 1.7432 / 49.34 | element 5, asphere |
| 10 | -40.0312 | 0.1 | air | asphere |
| 11 | 6.2476 | 1.1 | 1.92286 / 20.1 | element 6 |
| 12 | 2.9815 | d12 | air |  |
| 13 | 37.0133 | 2.4341 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -9.2906 | d14 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.2014 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.9358 | 1.7221E-05 | -8.4549E-07 | 2.0978E-08 | -3.8409E-11 |
| 2 | -1.4315 | 1.7746E-06 | 4.2666E-08 | 1.7609E-08 | -1.8044E-10 |
| 3 | 8.5291 | -9.1235E-04 | 3.3157E-05 | -5.2667E-07 | 4.2126E-09 |
| 4 | -1.6973 | 6.624E-04 | -4.969E-06 | -1.8842E-06 | 3.4072E-08 |
| 5 | 122.947 | 1.2621E-03 | -6.1794E-05 | 0 | -2.4152E-07 |
| 6 | 0 | 6E-04 | -3E-05 | 0 | -2.4152E-07 |
| 7 | 0 | 0 | -2E-05 | 0 | -2.4152E-07 |
| 9 | -0.8591 | 1.0435E-04 | -1.1049E-07 | -1.9982E-06 | -2.4152E-07 |
| 10 | 29.289 | 4.4251E-04 | -4.642E-05 | -4.3674E-07 | 3.0514E-09 |
| 13 | -4.9538 | -2.0035E-05 | 4.9528E-06 | -2.3417E-07 | 3.0514E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.77084 | mm | 0.0271 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.20139 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 32.8 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.45173 | mm | 0.0498 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.20499 | mm | 0.00623 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 25.40909 | mm | 0.102 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.19426 | mm | 0.0127 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
