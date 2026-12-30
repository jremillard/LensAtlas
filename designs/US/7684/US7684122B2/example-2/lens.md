# Zoom lens, 11 elements, 5.07 to 17.4 mm, f/3.5 to 4.9

- lens: US7684122B2/example-2
- source: US7684122B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 17.4
- f_number: 3.5 to 4.9
- half_field_deg: 40.125 to 12.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system using the same".
It has 11 elements and 6 aspheric surfaces. The focal length is 5.07 to 17.4 mm at f/3.5 to 4.9,
with a half field of 40.125 to 12.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.5 | 40.125 | 0.6 | 10.55 | 5.97 | 1.51 |
| 2 | 9.4 | 4.2 | 21.95 | 6.55 | 4.6 | 4.13 | 3.36 |
| 3 | 17.4 | 4.9 | 12.12 | 10.64 | 0.5 | 2.05 | 5.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -153.902 | 0.8 | 2.0017 / 20.6 | element 1 |
| 2 | 12.979 | 1.91 | air | asphere |
| 3 | infinity | 8.5 | 1.90366 / 31.31 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 10.604 | 2.58 | 1.80139 / 45.45 | element 2, asphere |
| 6 | -74.045 | d6 | air | asphere |
| 7 | 180.77 | 0.5 | 1.883 / 40.76 | element 3 |
| 8 | 7.336 | 1.28 | air |  |
| 9 | -14.37 | 0.45 | 1.883 / 40.76 | element 4 |
| 10 | 8.729 | 1.15 | 1.92286 / 20.88 | element 5 |
| 11 | -62.471 | d11 | air |  |
| 12 | 8.946 | 1.54 | 1.6779 / 55.34 | element 6, asphere |
| 13 | -116.82 | 1 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 9.447 | 2.58 | 1.62299 / 58.12 | element 7, asphere |
| 16 | -6.914 | 0.54 | 1.92286 / 20.88 | element 8 |
| 17 | -12.28 | d17 | air |  |
| 18 | -20.311 | 0.5 | 2.0033 / 28.27 | element 9 |
| 19 | 5.042 | 3.1 | 1.51633 / 64.14 | element 10 |
| 20 | -23.168 | 0.9 | air |  |
| 21 | 11.413 | 1.8 | 1.84666 / 23.78 | element 11 |
| 22 | 14.325 | 3.32 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.79166E-04 | -4.73057E-09 | -2.98332E-09 | -3.77581E-11 |
| 5 | 0 | -1.23552E-04 | -1.59616E-07 | -7.97986E-09 | -3.77581E-11 |
| 6 | 0 | 5.80825E-05 | 3.64807E-08 | -1.36016E-08 | 1.80629E-10 |
| 12 | 0 | -1.30705E-04 | -1.84239E-05 | 5.36309E-06 | -3.20137E-07 |
| 13 | 0 | 8.59092E-05 | -2.59294E-05 | 7.40107E-06 | -4.60471E-07 |
| 15 | 0 | -3.73446E-04 | 1.40361E-05 | -2.39746E-06 | 1.26173E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
