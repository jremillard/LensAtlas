# Zoom lens, 10 elements, 4.8 to 33.6 mm, f/2.95 to 5.98

- lens: US8472124B2/example-8
- source: US8472124B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 33.6
- f_number: 2.95 to 5.98
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 9 aspheric surfaces. The focal length
is 4.8 to 33.6 mm at f/2.95 to 5.98, with a half field of 42.6 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.79979 | 2.9486 | 42.6 | 0.3 | 9.35831 | 2.60068 | 3.29013 |
| 2 | 12.6331 | 4.1986 | not given | 5.79503 | 4.07745 | 7.51586 | 2.99363 |
| 3 | 33.5998 | 5.9801 | not given | 10.80364 | 0.7 | 14.94905 | 1.49748 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3956 | 0.1 | 1.67233 / 20.43 | element 1, asphere |
| 2 | 9.4199 | 2.9979 | 1.6935 / 53.2 | element 2, asphere |
| 3 | 31.0851 | d3 | air | asphere |
| 4 | 31.1783 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 4.1032 | 2.3 | air |  |
| 6 | -20.7918 | 0.7 | 1.67233 / 20.43 | element 4, asphere |
| 7 | -5.8661 | 0.8 | 1.6935 / 53.2 | element 5, asphere |
| 8 | -22.0338 | d8 | air | asphere |
| 9 | infinity | -0.3 | air | stop |
| 10 | 5.2051 | 1.8017 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -8.5222 | 0.1 | air | asphere |
| 12 | 7.3282 | 1.6052 | 1.6968 / 55.53 | element 7 |
| 13 | -11.1472 | 0.3 | 1.69895 / 30.13 | element 8 |
| 14 | 3.3715 | d14 | air |  |
| 15 | -12.6078 | 1.5 | 1.53071 / 55.69 | element 9 |
| 16 | -7.6804 | d16 | air |  |
| 17 | 17.8893 | 1.2 | 1.53071 / 55.69 | element 10, asphere |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.5484E-05 | 6.7032E-07 | 2.6208E-09 | 0 |
| 2 | 0 | -4.4436E-05 | 6.0508E-07 | 4.9964E-09 | 0 |
| 3 | 0 | -2.9796E-05 | 2.2967E-06 | -2.1107E-08 | 1.1132E-10 |
| 6 | 32.7737 | -7.2854E-04 | 4.4767E-05 | -1.0994E-05 | 3.5289E-07 |
| 7 | 0 | -2.7837E-04 | -7.9018E-05 | 0 | 0 |
| 8 | 0 | -1.6089E-03 | 2.9889E-07 | -3.6133E-06 | 0 |
| 10 | 0.164 | -1.9479E-03 | 7.4446E-06 | 8.9493E-06 | -3.9133E-07 |
| 11 | -6.0027 | -7.9393E-04 | 4.1451E-05 | 1.1822E-05 | 0 |
| 17 | 0 | -1.2037E-03 | 1.9236E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79979 | mm | 0.0192 | printed | lens table of Example 8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.6 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 12.6331 | mm | 0.0505 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 33.5998 | mm | 0.134 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
