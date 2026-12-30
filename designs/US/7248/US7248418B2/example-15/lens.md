# Zoom lens, 9 elements, 6.3 to 18.9 mm, f/2.4 to 5

- lens: US7248418B2/example-15
- source: US7248418B2
- example: Example 15, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 18.9
- f_number: 2.4 to 5
- half_field_deg: 29.3 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 9 elements and 2 aspheric surfaces. The focal length is 6.3 to 18.9 mm
at f/2.4 to 5, with a half field of 29.3 to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.4 | 29.3 | 0.538 | 11.323 | 7.713 | 0.2 | 0.57567 |
| 2 | not given | not given | not given | 4.63 | 3.56 | 6.817 | 4.767 | 0.512708 |
| 3 | 18.9 | 5 | 10.5 | 2.984 | 0.977 | 6.255 | 9.558 | 0.405049 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.924 | 0.85 | 1.9229 / 18.9 | element 1 |
| 2 | 8.91 | 2.5 | air |  |
| 3 | infinity | 11 | 1.804 / 46.6 |  |
| 4 | infinity | 0.678 | air |  |
| 5 | -23.391 | 1.177 | 1.7552 / 27.5 | element 2 |
| 6 | -11.961 | d6 | air |  |
| 7 | -10.497 | 0.4 | 1.6223 / 53.2 | element 3 |
| 8 | 12.206 | 0.33 | air |  |
| 9 | 11.62 | 1.8 | 1.8467 / 23.8 | element 4 |
| 10 | 59.986 | d10 | air |  |
| 11 | 6.292 | 3.5 | 1.4875 / 70.2 | element 5 |
| 12 | -6.754 | 0.38 | 1.834 / 37.2 | element 6 |
| 13 | -31.948 | 0.2 | air |  |
| 14 | 8.673 | 2.222 | 1.4875 / 70.2 | element 7, asphere |
| 15 | -6.441 | 0.085 | air | asphere |
| 16 | -18.741 | 0.8 | 1.834 / 37.2 | element 8 |
| 17 | 30.053 | d17 | air |  |
| 18 | -4.5 | 0.5 | 1.834 / 37.2 | element 9 |
| 19 | -10.13 | d19 | air |  |
| 20 | infinity | 0.6 | 1.5163 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -7.8721E-04 | -3.17E-05 | 6.1625E-07 | -1.0793E-07 |
| 15 | 0 | 1.1193E-03 | -3.4844E-05 | 1.3647E-06 | -9.4562E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.051 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 18.9 | mm | 0.0756 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Stop: the text says that it is on the object side of the third lens unit and gives no distance.
- The focal length of position 2 is not printed.
