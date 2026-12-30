# Zoom lens, 16 elements, 30.984 to 64.072 mm, f/2

- lens: US11846764B2/example-5
- source: US11846764B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.984 to 64.072
- f_number: 2
- half_field_deg: 24.62 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens, imaging optical device, and digital
apparatus". It has 16 elements and 4 aspheric surfaces. The focal length is 30.984 to 64.072 mm at
f/2, with a half field of 24.62 to 12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.984 | 2 | 24.622 | 4.121 | 15.948 | 29.619 | 3.282 | 13.191 |
| 2 | 44.639 | 2 | 17.646 | 22.578 | 8.302 | 15.507 | 6.117 | 13.657 |
| 3 | 64.072 | 2 | 12.496 | 34.261 | 2.838 | 1.742 | 8.993 | 18.326 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.747 | 9.093 | 1.62041 / 60.34 | element 1 |
| 2 | -4231.234 | d2 | air |  |
| 3 | 389.905 | 2.101 | 1.834 / 37.16 | element 2 |
| 4 | 36.958 | 9.285 | air |  |
| 5 | -137.547 | 1.851 | 1.8061 / 40.73 | element 3 |
| 6 | 38.21 | 5.269 | 2.001 / 29.13 | element 4 |
| 7 | 130.771 | d7 | air |  |
| 8 | 94.43 | 1.851 | 1.48749 / 70.44 | element 5 |
| 9 | 44.748 | 4.691 | 1.84666 / 23.78 | element 6 |
| 10 | 165.891 | d10 | air |  |
| 11 | 80.459 | 4.627 | 1.58313 / 59.46 | element 7, asphere |
| 12 | -528.861 | 3.907 | air | asphere |
| 13 | infinity | 6.373 | air | stop |
| 14 | -53.306 | 1.969 | 1.72825 / 28.32 | element 8 |
| 15 | 164.124 | 8.447 | 1.497 / 81.61 | element 9 |
| 16 | -55.829 | 0.197 | air |  |
| 17 | 179.277 | 9.341 | 1.59282 / 68.62 | element 10 |
| 18 | -55.097 | 0.197 | air |  |
| 19 | 48.859 | 2.101 | 1.801 / 34.97 | element 11 |
| 20 | 25.861 | 13.177 | 1.59282 / 68.62 | element 12 |
| 21 | -242.253 | d21 | air |  |
| 22 | 102.358 | 1.707 | 1.6935 / 53.2 | element 13, asphere |
| 23 | 24.648 | d23 | air | asphere |
| 24 | 52.182 | 6.491 | 1.95375 / 32.32 | element 14 |
| 25 | -70.683 | 1.647 | air |  |
| 26 | -85.48 | 1.589 | 1.68893 / 31.16 | element 15 |
| 27 | 28.361 | 4.253 | 1.91082 / 35.25 | element 16 |
| 28 | 49.868 | 23.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.8732E-06 | -5.1904E-09 | -2.0546E-11 | -2.0037E-14 |
| 12 | 0 | 3.3028E-06 | -2.7258E-09 | -2.9138E-11 | 0 |
| 22 | 0 | -1.8064E-06 | -5.9294E-10 | -1.3208E-11 | 2.6206E-14 |
| 23 | 0 | -2.7807E-06 | -6.4726E-09 | -1.8245E-11 | -2.7772E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.984 | mm | 0.124 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.499 | mm | 0.094 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 44.639 | mm | 0.179 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.499 | mm | 0.094 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 64.072 | mm | 0.256 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.499 | mm | 0.094 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
