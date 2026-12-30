# Zoom lens, 14 elements, 5.36 to 15.33 mm, f/1.88 to 2.87

- lens: US10288853B2/example-4
- source: US10288853B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.36 to 15.33
- f_number: 1.88 to 2.87
- half_field_deg: 41.4 to 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens and image pickup device". It has 14
elements and 7 aspheric surfaces. The focal length is 5.36 to 15.33 mm at f/1.88 to 2.87, with a
half field of 41.4 to 17.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.36 | 1.88 | 41.4 | 1.44 | 9.943 | 8.598 | 2.901 | 1.48 |
| 2 | 9.34 | 2.2 | 26.8 | 7.342 | 4.041 | 5.838 | 2.754 | 4.383 |
| 3 | 15.33 | 2.87 | 17.1 | 8.653 | 2.73 | 0.5 | 2.913 | 9.563 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.837 | 1.26 | 1.80518 / 25.4 | element 1 |
| 2 | 14.674 | 0.01 | 1.5141 / 42.6 | element 2 |
| 3 | 14.674 | 4.19 | 1.734 / 51.4 | element 3 |
| 4 | 34.23 | d4 | air |  |
| 5 | 872.881 | 1.286 | 1.80139 / 45.4 | element 4, asphere |
| 6 | 6.57 | 5.316 | air | asphere |
| 7 | -7.434 | 0.65 | 1.83481 / 42.7 | element 5 |
| 8 | -11.422 | 0.15 | air |  |
| 9 | 3710.155 | 1.569 | 1.94595 / 18 | element 6 |
| 10 | -30.926 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 13.561 | 1.666 | 1.80139 / 45.4 | element 7, asphere |
| 13 | 3803.986 | 0.2 | air | asphere |
| 14 | 15.49 | 0.879 | 1.75501 / 51.1 | element 8, asphere |
| 15 | 8.721 | 0.01 | 1.5141 / 42.6 | element 9 |
| 16 | 8.721 | 3.887 | 1.497 / 81.6 | element 10 |
| 17 | -11.244 | 0.15 | air |  |
| 18 | 59.415 | 1.115 | 1.78472 / 25.6 | element 11 |
| 19 | 8.418 | d19 | air |  |
| 20 | 36.903 | 1.597 | 1.497 / 81.6 | element 12 |
| 21 | -16.843 | d21 | air |  |
| 22 | 26.652 | 2.234 | 1.497 / 81.6 | element 13 |
| 23 | -32.621 | 1.425 | air |  |
| 24 | -17.057 | 2.267 | 1.53048 / 55.7 | element 14, asphere |
| 25 | -103.31 | 0.5 | air | asphere |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.329 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.5236E-04 | 1.0346E-05 | -2.2107E-07 | 2.3641E-09 | -9.8379E-12 |
| 6 | -2.1864 | 4.1224E-04 | 2.4314E-07 | 6.3054E-07 | -2.2307E-08 | 2.6591E-10 |
| 12 | 0.05217 | -2.7592E-06 | 1.2876E-05 | 4.168E-07 | -2.5439E-08 | 2.4263E-10 |
| 13 | 0 | 3.2293E-04 | 4.7513E-05 | -7.8634E-07 | -1.1284E-08 | 1.6793E-10 |
| 14 | -2.1361 | 9.2149E-05 | 4.2345E-05 | -2.0336E-06 | 3.9889E-08 | -3.022E-10 |
| 24 | 0 | 2.7018E-04 | -9.7607E-06 | -6.0445E-08 | 1.2107E-08 | -2.7572E-10 |
| 25 | 0 | 4.3505E-04 | -3.4311E-05 | 5.9244E-07 | -2.4476E-09 | -6.4554E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.36 | mm | 0.0214 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 9.34 | mm | 0.0374 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 15.33 | mm | 0.0613 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks it (S).
