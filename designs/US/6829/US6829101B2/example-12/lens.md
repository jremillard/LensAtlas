# Zoom lens, 7 elements, 4.49946 to 12.89906 mm, f/2.5943 to 4.5554

- lens: US6829101B2/example-12
- source: US6829101B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.49946 to 12.89906
- f_number: 2.5943 to 4.5554
- half_field_deg: 33.3 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has 7
elements and 3 aspheric surfaces. The focal length is 4.49946 to 12.89906 mm at f/2.5943 to 4.5554,
with a half field of 33.3 to 12.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.49946 | 2.5943 | 33.3 | 12.63777 | 2.53628 | 0.92173 |
| 2 | 8.69114 | 3.4614 | 17.9 | 3.67812 | 6.49668 | 1.85245 |
| 3 | 12.89906 | 4.5554 | 12.3 | 1.5 | 12.98144 | 0.99588 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.2184 | 0.7 | 1.8061 / 40.92 | element 1 |
| 2 | 4.6497 | 2 | air | asphere |
| 3 | 8.3957 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 19.5987 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 132.5487 | 0.7 | 1.6968 / 55.53 | element 3 |
| 7 | 9.3894 | 2 | 1.618 / 63.33 | element 4 |
| 8 | -7.9922 | 0.15 | air | asphere |
| 9 | 3.4987 | 1.8 | 1.7432 / 49.34 | element 5, asphere |
| 10 | 6.9089 | 0.7 | 1.84666 / 23.78 | element 6 |
| 11 | 2.5638 | d11 | air |  |
| 12 | 18.7489 | 1.8 | 1.58913 / 61.14 | element 7 |
| 13 | -19.7491 | d13 | air |  |
| 14 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.2099 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.1025E-03 | 3.8561E-05 | -4.3968E-06 |
| 8 | 0 | 1.8035E-03 | -2.3483E-04 | 1.2407E-05 |
| 9 | 0 | 9.9312E-04 | -1.9052E-04 | 3.477E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49946 | mm | 0.018 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 8.69114 | mm | 0.0348 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 12.89906 | mm | 0.0516 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
