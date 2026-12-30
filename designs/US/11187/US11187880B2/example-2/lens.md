# Zoom lens, 17 elements, 13.523 to 31.838 mm, f/2.2

- lens: US11187880B2/example-2
- source: US11187880B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.523 to 31.838
- f_number: 2.2
- half_field_deg: 46.4 to 24.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image pickup optical device, and
digital apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 13.523 to 31.838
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
| 1 | 13.523 | 2.2 | 46.4 | 0.788 | 29.159 | 17.106 | 3.282 | 4.117 |
| 2 | 20.744 | 2.2 | 34.394 | 14.607 | 11.896 | 7.955 | 11.076 | 5.563 |
| 3 | 31.838 | 2.2 | 24.037 | 33.051 | 2.317 | 1.987 | 19.675 | 10.515 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.798 | 7.446 | 1.62299 / 58.12 | element 1 |
| 2 | 239.554 | d2 | air |  |
| 3 | 111.538 | 3.02 | 1.834 / 37.16 | element 2 |
| 4 | 24.388 | 12.132 | air |  |
| 5 | 350.236 | 2.626 | 1.58313 / 59.46 | element 3, asphere |
| 6 | 32.444 | 8.393 | air | asphere |
| 7 | -57.405 | 1.983 | 1.497 / 81.61 | element 4 |
| 8 | 54.472 | 5.992 | 2.001 / 29.13 | element 5 |
| 9 | infinity | d9 | air |  |
| 10 | 126.889 | 1.72 | 1.48749 / 70.44 | element 6 |
| 11 | 41.72 | 4.614 | 1.801 / 34.97 | element 7 |
| 12 | 131.111 | d12 | air |  |
| 13 | 93.219 | 4.497 | 1.58313 / 59.46 | element 8, asphere |
| 14 | -182.072 | 3.738 | air | asphere |
| 15 | infinity | 5.289 | air | stop |
| 16 | -81.847 | 1.969 | 1.72047 / 34.71 | element 9 |
| 17 | 73.954 | 10.137 | 1.48749 / 70.44 | element 10 |
| 18 | -56.054 | 0.197 | air |  |
| 19 | 73.077 | 11.771 | 1.497 / 81.61 | element 11 |
| 20 | -52.33 | 0.197 | air |  |
| 21 | 60.046 | 2.102 | 1.801 / 34.97 | element 12 |
| 22 | 23.481 | 13.469 | 1.59282 / 68.62 | element 13 |
| 23 | -282.247 | d23 | air |  |
| 24 | 319.332 | 1.221 | 1.762 / 40.1 | element 14 |
| 25 | 17.124 | 3.913 | 1.80518 / 25.46 | element 15 |
| 26 | 27.02 | d26 | air |  |
| 27 | 29.938 | 11.743 | 1.497 / 81.61 | element 16 |
| 28 | -29.938 | 0.76 | air |  |
| 29 | -96.289 | 1.838 | 1.8061 / 40.73 | element 17, asphere |
| 30 | -1312.991 | 19.85 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 6.4219E-06 | -3.5838E-08 | 1.0623E-10 | -1.9974E-13 | 1.5034E-16 |
| 6 | 0 | 8.2647E-08 | -4.9705E-08 | 1.5339E-10 | -3.6618E-13 | 3.472E-16 |
| 13 | 0 | -2.5035E-06 | -2.4245E-09 | 2.0117E-12 | -4.2546E-15 | 0 |
| 14 | 0 | 3.8466E-06 | -6.5759E-10 | 2.0793E-12 | 0 | 0 |
| 29 | 0 | -4.2929E-05 | 6.4523E-08 | 1.4232E-10 | -8.5105E-13 | 0 |
| 30 | 0 | -3.318E-05 | 8.5486E-08 | 5.0997E-11 | -5.6758E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.523 | mm | 0.0541 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.85 | mm | 0.0794 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 20.744 | mm | 0.083 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.85 | mm | 0.0794 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31.838 | mm | 0.127 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.85 | mm | 0.0794 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
