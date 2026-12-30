# Zoom lens, 18 elements, 16.5 to 48.5 mm, f/2.9

- lens: US11307393B2/example-4
- source: US11307393B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 48.5
- f_number: 2.9
- half_field_deg: 42 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, interchangeable lens, and
imaging apparatus". It has 18 elements and 4 aspheric surfaces. The focal length is 16.5 to 48.5 mm
at f/2.9, with a half field of 42 to 16.1 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d20 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 2.9 | 42 | 1 | 7.993 | 23.724 | 2 | 12.349 | 38.613024 |
| 2 | 28.1 | 2.9 | 26.7 | 13.985 | 8.005 | 10.125 | 7.97 | 6.419 | 46.2957 |
| 3 | 48.5 | 2.9 | 16.1 | 31.376 | 8.847 | 2 | 12.349 | 2 | 58.97837 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2451.756 | 2.26 | 1.84666 / 23.78 | element 1 |
| 2 | 165.561 | 4.46 | 1.788 / 47.37 | element 2 |
| 3 | 2335.532 | 0.15 | air |  |
| 4 | 63.208 | 6.26 | 1.755 / 52.32 | element 3 |
| 5 | 181.795 | d5 | air |  |
| 6 | 114.364 | 0.05 | 1.5297 / 42.7 | element 4, asphere |
| 7 | 73.287 | 1.5 | 1.83481 / 42.74 | element 5 |
| 8 | 16 | 9.01 | air |  |
| 9 | -112.009 | 1.4 | 1.734 / 51.47 | element 6 |
| 10 | 44.41 | 5.52 | 1.68948 / 31.02 | element 7 |
| 11 | -85.317 | d11 | air | asphere |
| 12 | -27.853 | 1.4 | 1.603 / 65.44 | element 8 |
| 13 | 191.609 | 3.02 | 1.85478 / 24.8 | element 9 |
| 14 | -128.098 | d14 | air |  |
| 15 | 34.776 | 6.49 | 1.55332 / 71.68 | element 10 |
| 16 | -58.842 | 1 | air |  |
| 17 | infinity | 2.3 | air | stop |
| 18 | 56.494 | 6.22 | 1.61881 / 63.85 | element 11, asphere |
| 19 | -33.032 | 1.4 | 1.84666 / 23.78 | element 12 |
| 20 | -79.415 | d20 | air |  |
| 21 | -147.237 | 1.4 | 2.001 / 29.13 | element 13 |
| 22 | 107.016 | 1.16 | air |  |
| 23 | -135.833 | 1.4 | 1.8061 / 40.93 | element 14 |
| 24 | 25.162 | 3.71 | 1.94595 / 17.98 | element 15 |
| 25 | 102.481 | d25 | air |  |
| 26 | 107.499 | 1.4 | 1.85478 / 24.8 | element 16 |
| 27 | 26.02 | 5.78 | 1.497 / 81.54 | element 17 |
| 28 | -54.639 | 0.15 | air |  |
| 29 | 58.071 | 5.89 | 1.4971 / 81.56 | element 18, asphere |
| 30 | -40.822 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.20367E-05 | -2.07979E-08 | 1.96627E-11 | -1.80585E-14 |
| 11 | 28.84614 | -6.92047E-08 | 9.3942E-10 | -1.20445E-10 | 4.12078E-13 |
| 18 | 0 | -9.05652E-06 | -1.05668E-08 | 3.82396E-12 | -4.30322E-14 |
| 29 | 0 | -3.22815E-06 | 1.43652E-08 | -6.60275E-11 | 2.0102E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 28.1 | mm | 0.112 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Half field: the patent prints 46.1 degrees for the long end. That is a misprint for 16.1: the
  focal length is 48.5 mm and the image height 14.24 mm, and the other examples print 16.1.
