# Zoom lens, 16 elements, 7.272 to 74.7 mm, f/2.8 to 3.5

- lens: US6594087B2/example-16
- source: US6594087B2
- example: Example 16, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.272 to 74.7
- f_number: 2.8 to 3.5
- half_field_deg: 40.17 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements and 3
aspheric surfaces. The focal length is 7.272 to 74.7 mm at f/2.8 to 3.5, with a half field of 40.17
to 4.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d22 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.27185 | 2.8 | 40.17 | 1.36006 | 54.70456 | 17.26301 | 1.5 | 7.85799 | 4.64 |
| 2 | 23.29749 | 3.5 | 13.97 | 30.12912 | 12.24625 | 9.52391 | 6.53585 | 6.35824 | 8.846 |
| 3 | 74.69992 | 3.5 | 4.4 | 58.31748 | 1.70314 | 1.02608 | 16.09191 | 6.81641 | 7.324 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.046 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 57.369 | 0.0798 | air |  |
| 3 | 56.8758 | 6.9751 | 1.497 / 81.54 | element 2 |
| 4 | 362.0517 | 0.2 | air |  |
| 5 | 73.3775 | 4.4654 | 1.60311 / 60.64 | element 3 |
| 6 | 289.7112 | d6 | air |  |
| 7 | 177.0825 | 1.5 | 1.7725 / 49.6 | element 4 |
| 8 | 16.8427 | 7.9 | air |  |
| 9 | -29.2679 | 1.3643 | 1.7725 / 49.6 | element 5, asphere |
| 10 | 67.6142 | 3.5642 | air |  |
| 11 | 117.8157 | 4.8943 | 1.72825 / 28.46 | element 6 |
| 12 | -31.3298 | 0.5 | air |  |
| 13 | -63.4774 | 1 | 1.744 / 44.78 | element 7 |
| 14 | -239.8825 | d14 | air |  |
| 15 | -435.4231 | 1.268 | 1.72825 / 28.46 | element 8 |
| 16 | 514.6994 | 1.3139 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 20.0387 | 5.6776 | 1.497 / 81.54 | element 9, asphere |
| 19 | -73.124 | 0.1774 | air |  |
| 20 | 46.3298 | 1.141 | 1.8044 / 39.59 | element 10 |
| 21 | 13.8759 | 5.4223 | 1.60311 / 60.64 | element 11 |
| 22 | -120.002 | d22 | air |  |
| 23 | -55.7471 | 0.9 | 1.51633 / 64.14 | element 12 |
| 24 | 11.2108 | 1.8651 | 1.84666 / 23.78 | element 13 |
| 25 | 15.9872 | d25 | air |  |
| 26 | 55.1052 | 2.9459 | 1.497 / 81.54 | element 14 |
| 27 | -28.6459 | 0.15 | air | asphere |
| 28 | 69.1964 | 4.5501 | 1.60311 / 60.64 | element 15 |
| 29 | -13.8791 | 1 | 1.84666 / 23.78 | element 16 |
| 30 | -46.4615 | d30 | air |  |
| 31 | infinity | 16 | 1.51633 / 64.14 |  |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 34 | infinity | 1 | air |  |
| 35 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 36 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 8.8395E-06 | 5.0711E-09 | -1.9545E-11 |
| 18 | 0 | -2.0678E-05 | -6.4243E-09 | 2.3028E-11 |
| 27 | 0 | -3.0971E-06 | -9.4407E-09 | 1.9644E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.27185 | mm | 0.0291 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 23.29749 | mm | 0.0932 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 74.69992 | mm | 0.299 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
