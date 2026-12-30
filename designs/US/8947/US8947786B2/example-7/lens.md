# Zoom lens, 12 elements, 2.75 to 9.47 mm, f/1.49 to 2.95

- lens: US8947786B2/example-7
- source: US8947786B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.75 to 9.47
- f_number: 1.49 to 2.95
- half_field_deg: 68.405 to 19.805
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 12 elements and 2 aspheric surfaces. The focal length is 2.75 to 9.47 mm
at f/1.49 to 2.95, with a half field of 68.405 to 19.805 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d15 | d23 |
|---|---|---|---|---|---|---|
| 1 | 2.75 | 1.49 | 68.405 | 16.22 | 11.71 | 5 |
| 2 | 6.11 | 1.97 | 30.615 | 2.44 | 6.53 | 10.18 |
| 3 | 9.47 | 2.95 | 19.805 | 2.13 | 1.35 | 15.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.018 | 4 | 1.7725 / 49.6 | element 1 |
| 2 | 21.8947 | 4.52 | air |  |
| 3 | 29.5193 | 4 | 1.48749 / 70.2 | element 2 |
| 4 | 13.9897 | 3.76 | air |  |
| 5 | 22.4382 | 1 | 1.48749 / 70.2 | element 3 |
| 6 | 10.4099 | 3.84 | air |  |
| 7 | 26.6269 | 0.8 | 1.48749 / 70.2 | element 4 |
| 8 | 8.6909 | 4.42 | air |  |
| 9 | -36.7758 | 0.8 | 1.75455 / 45.2 | element 5 |
| 10 | 43.757 | 0.1 | air |  |
| 11 | 18.4874 | 2.6 | 1.84666 / 23.8 | element 6 |
| 12 | -57.862 | 0.67 | air |  |
| 13 | -21.6439 | 0.8 | 1.82626 / 38 | element 7 |
| 14 | -496.7408 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 10.7317 | 2.48 | 1.497 / 81.5 | element 8, asphere |
| 17 | 369.1512 | 0.1 | air | asphere |
| 18 | 21.7834 | 0.8 | 1.72916 / 54.7 | element 9 |
| 19 | 9.7866 | 4.89 | 1.43875 / 94.9 | element 10 |
| 20 | -9.3938 | 0.1 | air |  |
| 21 | 17.2344 | 0.8 | 1.8061 / 40.9 | element 11 |
| 22 | 7.1449 | 5.99 | 1.43875 / 94.9 | element 12 |
| 23 | -274.3322 | d23 | air |  |
| 24 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 25 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 16 | 2.33674 | 3.1413E-05 | -4.92477E-04 | 4.90741E-05 | -7.15532E-06 | -4.32354E-06 | 1.09342E-08 | 2.90526E-07 |
| 17 | -159849 | 7.91782E-05 | 6.96254E-04 | -3.29378E-04 | 1.05806E-04 | -1.02914E-05 | -1.77944E-06 | -6.89067E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 16 | -6.23907E-08 | -4.72063E-09 | -3.62859E-10 | 7.07532E-10 | 2.91686E-11 | -1.12824E-11 | -3.92963E-12 |
| 17 | 8.57574E-08 | 1.17004E-08 | -3.26422E-09 | 1.53657E-10 | -1.21275E-10 | 5.55279E-12 | 3.41109E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 16 | -3.16009E-13 | 5.35843E-14 | 4.43838E-14 | -5.34791E-15 |
| 17 | 3.33922E-13 | -6.24197E-14 | -2.10377E-14 | 2.60884E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.75 | mm | 0.011 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 6.11 | mm | 0.0244 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 9.47 | mm | 0.0379 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
