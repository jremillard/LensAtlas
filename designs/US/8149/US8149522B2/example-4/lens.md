# Zoom lens, 11 elements, 5.03419 to 48.55042 mm, f/3.2977 to 6

- lens: US8149522B2/example-4
- source: US8149522B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.03419 to 48.55042
- f_number: 3.2977 to 6
- half_field_deg: 39.6 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 11 elements and 9 aspheric surfaces. The focal length
is 5.03419 to 48.55042 mm at f/3.2977 to 6, with a half field of 39.6 to 4.4 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.03419 | 3.2977 | 39.6 | 0.3 | 15.14557 | 2.11642 | 4.78275 |
| 2 | 15.58899 | 5.1712 | 13.3 | 9.29602 | 8.09879 | 11.81963 | 3.68484 |
| 3 | 48.55042 | 6 | 4.4 | 18.91361 | 1.64084 | 15.40884 | 3.0736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.4953 | 4 | 1.72916 / 54.68 | element 1 |
| 2 | -31.4546 | 0.15 | 1.5254 / 51.81 | element 2 |
| 3 | -28.3832 | 0.1 | 1.63387 / 23.38 | element 3, asphere |
| 4 | -168.2376 | d4 | air | asphere |
| 5 | 125.8195 | 0.8 | 1.85135 / 40.1 | element 4, asphere |
| 6 | 6.5968 | 2.7747 | air | asphere |
| 7 | -82.5733 | 1.7176 | 1.94595 / 17.98 | element 5 |
| 8 | -13.4813 | 0.7 | 1.7432 / 49.34 | element 6 |
| 9 | 58.9657 | d9 | air | asphere |
| 10 | infinity | 0 | air | stop |
| 11 | 4.6143 | 2.4971 | 1.59201 / 67.02 | element 7, asphere |
| 12 | -33.5712 | 0.101 | air | asphere |
| 13 | 7.9668 | 1.4475 | 1.497 / 81.54 | element 8 |
| 14 | -16.13 | 0.2 | 1.63419 / 23.39 | element 9 |
| 15 | -20.6364 | 0.42 | 1.62004 / 36.26 | element 10 |
| 16 | 3.4484 | d16 | air |  |
| 17 | 22.6755 | 2.3694 | 1.53071 / 55.69 | element 11, asphere |
| 18 | -13.121 | d18 | air | asphere |
| 19 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.2682 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -0.0016 | 4.8016E-05 | 6.5643E-08 | -1.6999E-09 | 0 | 0 | 0 |
| 4 | 0 | 1.6697E-05 | 1.9105E-08 | -2.5483E-10 | 3.2548E-13 | -1.1168E-14 | 0 |
| 5 | 0 | -1.3274E-04 | -1.9954E-07 | 2.8731E-08 | -3.0004E-10 | 0 | 0 |
| 6 | 0 | 7.5628E-05 | 2.3148E-06 | 1.8601E-07 | -1.3846E-08 | 0 | 0 |
| 9 | 0 | -3.7062E-04 | -7.3787E-06 | 3.2905E-07 | -9.5936E-10 | -9.8133E-11 | 0 |
| 11 | 0 | -3.9074E-04 | 2.9145E-04 | -1.1143E-04 | 2.0918E-05 | -1.3487E-06 | 0 |
| 12 | 0 | 1.3415E-03 | 5.5785E-04 | -2.5443E-04 | 6.0102E-05 | -4.8454E-06 | 0 |
| 17 | 0 | -4.8233E-05 | 1.2011E-06 | 0 | 0 | 1.792E-11 | 0 |
| 18 | 0 | 0 | 0 | 0 | 7.3081E-10 | 0 | 2.055E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.03419 | mm | 0.0201 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.26822 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.6 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.58899 | mm | 0.0624 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.27707 | mm | 0.00779 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 48.55042 | mm | 0.194 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.16274 | mm | 0.0243 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
