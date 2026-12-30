# Zoom lens, 9 elements, 6.02091 to 17.98914 mm, f/2.8018 to 3.6847

- lens: US6850373B2/example-1
- source: US6850373B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.02091 to 17.98914
- f_number: 2.8018 to 3.6847
- half_field_deg: 32.3 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 6.02091 to 17.98914 mm at
f/2.8018 to 3.6847, with a half field of 32.3 to 11.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d10 | d11 | d14 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.02091 | 2.8018 | 32.3 | 13.81034 | 1.59335 | 1.39678 | 6.18478 | 5.2821 | 1.3584 |
| 2 | 10.38642 | 3.1929 | 19 | 7.49989 | 7.88812 | 4.73086 | 5.032 | 3.10678 | 1.3584 |
| 3 | 17.98914 | 3.6847 | 11.2 | 0.79781 | 14.60612 | 8.71101 | 2.99514 | 1.15795 | 1.3584 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.8576 | 1.1 | 1.7432 / 49.34 | element 1 |
| 2 | 11.0536 | 3 | air |  |
| 3 | infinity | 12.5 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.4 | air |  |
| 5 | 45.371 | 2.2 | 1.8061 / 40.92 | element 2, asphere |
| 6 | -17.7512 | 0.7 | 1.51633 / 64.14 | element 3 |
| 7 | 14.3571 | d7 | air |  |
| 8 | 14.3503 | 3.5 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -12 | 0.7 | 1.84666 / 23.78 | element 5 |
| 10 | -45.8572 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -10.4621 | 0.7 | 1.48749 / 70.23 | element 6 |
| 13 | 8.567 | 1.6 | 1.8061 / 40.92 | element 7 |
| 14 | 26.4156 | d14 | air |  |
| 15 | 13.3825 | 3.5 | 1.7432 / 49.34 | element 8, asphere |
| 16 | -6 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | -14.5742 | d17 | air |  |
| 18 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 1.2258E-05 | 7.319E-07 | -3.7784E-09 |
| 8 | 0 | -5.3259E-06 | -6.4038E-07 | 1.8252E-09 |
| 15 | 0 | -1.5212E-04 | -5.5015E-06 | 1.5406E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.02091 | mm | 0.0241 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.38642 | mm | 0.0415 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.98914 | mm | 0.072 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the angles under "2ω", but they are half angles: with the printed picture
  diagonal of 7.3 mm the half field at the shortest focal length is 31 degrees.
