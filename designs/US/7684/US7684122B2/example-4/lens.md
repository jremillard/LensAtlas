# Zoom lens, 11 elements, 5.07 to 17.4 mm, f/3.6 to 5

- lens: US7684122B2/example-4
- source: US7684122B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 17.4
- f_number: 3.6 to 5
- half_field_deg: 40.28 to 12.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system using the same".
It has 11 elements and 5 aspheric surfaces. The focal length is 5.07 to 17.4 mm at f/3.6 to 5, with
a half field of 40.28 to 12.12 degrees. The table gives 3 positions.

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
| 1 | 5.07 | 3.6 | 40.28 | 0.6 | 10.22 | 6.32 | 1.51 |
| 2 | 9.4 | 4.3 | 22.155 | 6.46 | 4.36 | 4.36 | 3.48 |
| 3 | 17.4 | 5 | 12.12 | 10.32 | 0.5 | 2.05 | 5.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.265 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 10.388 | 1.94 | air |  |
| 3 | infinity | 8.4 | 1.90366 / 31.31 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 16.191 | 2.55 | 1.8208 / 42.71 | element 2, asphere |
| 6 | -23.992 | d6 | air | asphere |
| 7 | 75.7 | 0.5 | 1.883 / 40.76 | element 3 |
| 8 | 7.487 | 1.13 | air |  |
| 9 | -18.197 | 0.45 | 1.883 / 40.76 | element 4 |
| 10 | 6.886 | 1.22 | 1.92286 / 20.88 | element 5 |
| 11 | 76.975 | d11 | air |  |
| 12 | 9.531 | 1.53 | 1.6779 / 55.34 | element 6, asphere |
| 13 | -55.362 | 1 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 8.917 | 2.75 | 1.62299 / 58.12 | element 7, asphere |
| 16 | -6.211 | 0.54 | 1.92286 / 20.88 | element 8 |
| 17 | -11.293 | d17 | air |  |
| 18 | -22.013 | 0.5 | 2.0033 / 28.27 | element 9 |
| 19 | 4.213 | 2.98 | 1.64 / 60.08 | element 10 |
| 20 | 11.057 | 0.9 | air |  |
| 21 | 12.761 | 1.88 | 1.84666 / 23.78 | element 11 |
| 22 | -47.501 | 3.51 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.96007E-05 | 9.20191E-08 | -9.46895E-09 | -3.43126E-10 |
| 6 | 0 | -4.66055E-05 | 3.45368E-07 | -2.10437E-08 | -4.7011E-11 |
| 12 | 0 | -2.50803E-04 | -3.40928E-05 | 6.25715E-06 | -4.27674E-07 |
| 13 | 0 | -1.00039E-04 | -2.55299E-05 | 5.64606E-06 | -4.33993E-07 |
| 15 | 0 | -3.48071E-04 | -4.8751E-06 | 1.54082E-06 | -9.8901E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
