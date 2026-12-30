# Zoom lens, 7 elements, 6.452 to 25.497 mm, f/2.97 to 5.6

- lens: US8520135B2/example-4
- source: US8520135B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.452 to 25.497
- f_number: 2.97 to 5.6
- half_field_deg: 34.1 to 8.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 7 elements and 10 aspheric surfaces. The focal
length is 6.452 to 25.497 mm at f/2.97 to 5.6, with a half field of 34.1 to 8.53 degrees. The table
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
| 1 | 6.45208 | 2.9708 | 34.1 | 0.31924 | 9.45827 | 2.77791 | 4.0344 |
| 2 | 12.51638 | 4.1804 | 17.05 | 2.25737 | 5.3613 | 9.11561 | 2.78209 |
| 3 | 25.49743 | 5.6 | 8.525 | 5.02792 | 1.34833 | 15.30831 | 3.39431 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.7505 | 2.3212 | 1.497 / 81.54 | element 1, asphere |
| 2 | -34.9627 | d2 | air | asphere |
| 3 | -22.8401 | 0.7 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 6.4242 | 1.874 | air | asphere |
| 5 | -21.1421 | 0.8 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 17.8005 | 0.6046 | 1.63494 / 19 | element 4, asphere |
| 7 | 131.5083 | d7 | air | asphere |
| 8 | infinity | -0.1 | air | stop |
| 9 | 4.3682 | 1.8843 | 1.7432 / 49.34 | element 5, asphere |
| 10 | -63.9755 | 0.1 | air | asphere |
| 11 | 5.7772 | 1.1 | 1.92286 / 18.9 | element 6 |
| 12 | 2.94 | d12 | air |  |
| 13 | -166.6984 | 2.3259 | 1.52542 / 45 | element 7, asphere |
| 14 | -8.1475 | d14 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.0793 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.239 | -7.2413E-06 | -4.0959E-06 | 6.126E-11 | -2.3019E-09 |
| 2 | 4.6801 | 8.0872E-05 | -3.3793E-06 | -1.8316E-07 | 2.9694E-09 |
| 3 | 1.9022 | -6.0586E-04 | 6.1661E-05 | -2.1406E-06 | 2.6928E-08 |
| 4 | -0.0906 | -6.5916E-04 | 5.0762E-05 | 2.5205E-06 | -1.1728E-07 |
| 5 | 0 | 3.2402E-04 | 8.4797E-06 | 0 | -3.0304E-07 |
| 6 | 0 | -6E-04 | 0 | 0 | -3.0304E-07 |
| 7 | 7.1865 | -1.6E-04 | 0 | 0 | -3.0304E-07 |
| 9 | -3.0231 | 3.6716E-03 | -1.3025E-04 | 1.2545E-05 | -3.0304E-07 |
| 10 | -1.4301 | 8.5325E-04 | 2.7829E-05 | 4.3372E-06 | 1.2082E-08 |
| 13 | 9.6449 | -3.3648E-04 | 2.1031E-05 | -8.7568E-07 | 1.2082E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45208 | mm | 0.0258 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.0793 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.1 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.51638 | mm | 0.0501 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.13084 | mm | 0.00626 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 25.49743 | mm | 0.102 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.06664 | mm | 0.0127 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
