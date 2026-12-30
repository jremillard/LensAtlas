# Zoom lens, 7 elements, 6.331 to 17.312 mm, f/3.58 to 7.1

- lens: US8472125B2/example-6
- source: US8472125B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.331 to 17.312
- f_number: 3.58 to 7.1
- half_field_deg: 29.5 to 14.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
device, and digital device". It has 7 elements and 6 aspheric surfaces. The focal length is 6.331 to
17.312 mm at f/3.58 to 7.1, with a half field of 29.5 to 14.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.331 | 3.575 | 29.503 | 7.485 | 1.495 | 0.551 |
| 2 | 10.421 | 5.178 | 14.7515 | 4.584 | 0.5 | 4.42 |
| 3 | 17.312 | 7.1 | 14.7515 | 0.905 | 0.299 | 8.233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.6582 | 0.6017 | 1.4874 / 70.43 | element 1 |
| 2 | 19.588 | d2 | air |  |
| 3 | 2.6477 | 1.3355 | 1.58913 / 61.24 | element 2, asphere |
| 4 | 9.6106 | 0.1004 | air | asphere |
| 5 | 11.097 | 0.5 | 1.8291 / 41.9 | element 3 |
| 6 | 2.0182 | 0.01 | 1.514 / 42.83 | element 4 |
| 7 | 2.0182 | 1.6639 | 1.56909 / 61.33 | element 5 |
| 8 | -5.6982 | 0.1001 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 49.1135 | 0.6 | 1.53048 / 55.72 | element 6, asphere |
| 11 | 2.8943 | 1.5037 | air | asphere |
| 12 | 5.1142 | 1.1037 | 1.53048 / 55.72 | element 7, asphere |
| 13 | 6.1918 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.50512E-03 | 6.43329E-04 | -5.24537E-05 | 7.02653E-05 |
| 4 | 0 | 1.11651E-02 | 2.02226E-03 | -2.91277E-04 | 3.2375E-04 |
| 10 | 0 | -4.71934E-03 | -1.00792E-04 | 2.16727E-04 | 1.06804E-06 |
| 11 | 0 | -7.80656E-03 | -7.5219E-04 | 3.00546E-04 | -3.21351E-05 |
| 12 | 0 | -5.01676E-03 | -2.94759E-05 | 1.02364E-05 | 1.10577E-07 |
| 13 | 0 | -7.57986E-03 | 1.62809E-04 | -2.36264E-05 | 1.36748E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.331 | mm | 0.0253 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 1.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 29.503 deg, position 1 | 3.4 | mm | 0.068 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 10.421 | mm | 0.0417 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 17.312 | mm | 0.0692 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
