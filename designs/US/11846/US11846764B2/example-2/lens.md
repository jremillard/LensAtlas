# Zoom lens, 16 elements, 33.616 to 64.078 mm, f/2

- lens: US11846764B2/example-2
- source: US11846764B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.616 to 64.078
- f_number: 2
- half_field_deg: 22.9 to 12.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens, imaging optical device, and digital
apparatus". It has 16 elements and 4 aspheric surfaces. The focal length is 33.616 to 64.078 mm at
f/2, with a half field of 22.9 to 12.49 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.616 | 2 | 22.9 | 1.843 | 25.904 | 22.373 | 3.279 | 15.392 |
| 2 | 45.952 | 2 | 17.172 | 21.484 | 14.335 | 12.132 | 4.613 | 16.227 |
| 3 | 64.078 | 2 | 12.495 | 36.815 | 4.011 | 2.187 | 5.808 | 19.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.032 | 9.372 | 1.62041 / 60.34 | element 1 |
| 2 | -922.008 | d2 | air |  |
| 3 | 1397.732 | 2.363 | 1.59282 / 68.62 | element 2 |
| 4 | 32.317 | 11.218 | air |  |
| 5 | -158.086 | 1.983 | 1.69895 / 30.05 | element 3 |
| 6 | 34.441 | 6.41 | 2.001 / 29.13 | element 4 |
| 7 | 131.774 | d7 | air |  |
| 8 | 391.87 | 1.851 | 1.48749 / 70.44 | element 5 |
| 9 | 50.53 | 4.912 | 1.84666 / 23.78 | element 6 |
| 10 | 297.321 | d10 | air |  |
| 11 | 174.448 | 4.615 | 1.58313 / 59.46 | element 7, asphere |
| 12 | -96.145 | 3.414 | air | asphere |
| 13 | infinity | 5.196 | air | stop |
| 14 | -81.793 | 1.838 | 1.69895 / 30.05 | element 8 |
| 15 | 66.471 | 10.111 | 1.497 / 81.61 | element 9 |
| 16 | -52.878 | 0.197 | air |  |
| 17 | 285.688 | 6.044 | 1.59282 / 68.62 | element 10 |
| 18 | -77.204 | 0.197 | air |  |
| 19 | 85.075 | 1.969 | 1.6727 / 32.17 | element 11 |
| 20 | 33.037 | 12.405 | 1.59282 / 68.62 | element 12 |
| 21 | -68.424 | d21 | air |  |
| 22 | -3258.716 | 4.067 | 1.84666 / 23.78 | element 13 |
| 23 | -43.747 | 1.195 | 1.71736 / 29.5 | element 14 |
| 24 | 24.924 | d24 | air |  |
| 25 | 60.427 | 6.929 | 2.001 / 29.13 | element 15 |
| 26 | -56.938 | 2.919 | air |  |
| 27 | -38.507 | 1.969 | 1.8061 / 40.73 | element 16, asphere |
| 28 | -656.496 | 19.858 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -3.4517E-06 | 6.1976E-12 | -4.1754E-13 | -6.977E-16 |
| 12 | 0 | 2.9317E-06 | 1.0498E-09 | 1.3788E-13 | 0 |
| 27 | 0 | -9.6138E-07 | 3.647E-08 | -8.3787E-11 | 6.8409E-14 |
| 28 | 0 | -6.8467E-06 | 3.6554E-08 | -8.8098E-11 | 8.8328E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.616 | mm | 0.134 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.858 | mm | 0.0794 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 45.952 | mm | 0.184 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.858 | mm | 0.0794 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 64.078 | mm | 0.256 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.858 | mm | 0.0794 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
