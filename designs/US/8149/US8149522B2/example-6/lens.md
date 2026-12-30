# Zoom lens, 12 elements, 5.03259 to 48.55784 mm, f/3.2977 to 6

- lens: US8149522B2/example-6
- source: US8149522B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.03259 to 48.55784
- f_number: 3.2977 to 6
- half_field_deg: 39.2 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 12 elements and 10 aspheric surfaces. The focal
length is 5.03259 to 48.55784 mm at f/3.2977 to 6, with a half field of 39.2 to 4.4 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.03259 | 3.2977 | 39.2 | 0.3 | 15.14897 | 2.13488 | 4.837 |
| 2 | 15.58675 | 5.1712 | 13.2 | 9.31988 | 8.05782 | 11.83358 | 3.67982 |
| 3 | 48.55784 | 6 | 4.4 | 18.90484 | 1.55825 | 15.38651 | 2.92755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.9706 | 4 | 1.72916 / 54.68 | element 1 |
| 2 | -30.387 | 0.2 | 1.5254 / 51.81 | element 2 |
| 3 | -27.9298 | 0.1 | 1.63387 / 23.38 | element 3, asphere |
| 4 | -202.4159 | d4 | air | asphere |
| 5 | 109.3838 | 0.8 | 1.85135 / 40.1 | element 4, asphere |
| 6 | 6.617 | 2.7747 | air | asphere |
| 7 | -83.1273 | 1.7176 | 1.94595 / 17.98 | element 5 |
| 8 | -12.8051 | 0.5 | 1.63419 / 23.39 | element 6 |
| 9 | -13.296 | 0.7 | 1.7432 / 49.34 | element 7, asphere |
| 10 | 55.923 | d10 | air | asphere |
| 11 | infinity | 0 | air | stop |
| 12 | 4.5726 | 2.4175 | 1.59201 / 67.02 | element 8, asphere |
| 13 | -34.9432 | 0.101 | air | asphere |
| 14 | 8.0854 | 1.4746 | 1.497 / 81.54 | element 9 |
| 15 | -15.6925 | 0.2 | 1.63419 / 23.39 | element 10 |
| 16 | -21.1249 | 0.42 | 1.62004 / 36.26 | element 11 |
| 17 | 3.4226 | d17 | air |  |
| 18 | 21.8659 | 2.3087 | 1.53071 / 55.69 | element 12, asphere |
| 19 | -12.8969 | d19 | air | asphere |
| 20 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.1875 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -0.0013 | 7.316E-05 | -3.1268E-07 | 4.3765E-10 | 0 | 0 | 0 |
| 4 | 0 | 2.09E-05 | -1.7863E-08 | -5.6099E-10 | 7.6797E-12 | -3.7611E-14 | 0 |
| 5 | 0 | -1.3615E-04 | -6.3938E-07 | 3.2295E-08 | -2.3838E-10 | 0 | 0 |
| 6 | 0 | 3.142E-05 | -1.2555E-06 | 2.1634E-07 | -1.6669E-08 | 0 | 0 |
| 9 | 0 | 1.6099E-04 | 6.6511E-07 | -8.3282E-07 | 0 | 0 | 0 |
| 10 | 0 | -3.1397E-04 | -5.8089E-06 | 9.229E-08 | 4.2491E-09 | -8.0611E-11 | 0 |
| 12 | 0 | -3.5442E-04 | 2.3445E-04 | -8.4573E-05 | 1.6226E-05 | -1.0479E-06 | 0 |
| 13 | 0 | 1.402E-03 | 4.4211E-04 | -1.8311E-04 | 4.3797E-05 | -3.5031E-06 | 0 |
| 18 | 0 | -7.7606E-05 | 1.4857E-06 | 0 | 0 | 2.827E-10 | 0 |
| 19 | 0 | 0 | 0 | 0 | 5.4079E-09 | 0 | 2.1592E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.03259 | mm | 0.0201 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.18751 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.2 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 15.58675 | mm | 0.0623 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 48.55784 | mm | 0.194 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 3.67263). The
  patent means something else, or the number was misread.
