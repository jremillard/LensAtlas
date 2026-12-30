# Zoom lens, 4 elements, 6.001 to 17.943 mm, f/3.08 to 5.23

- lens: US7209296B2/example-3
- source: US7209296B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.001 to 17.943
- f_number: 3.08 to 5.23
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 4 elements and 8 aspheric surfaces. The focal length is 6.001 to
17.943 mm at f/3.08 to 5.23, with a half field of 3 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 6.001 | 3.0785 | 3 | 14.3857 | 9.238 |
| 2 | 11.9974 | 4.1576 | not given | 4.7841 | 14.0573 |
| 3 | 17.9434 | 5.2322 | not given | 1.6 | 18.8752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.6563 | 1 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 6.2347 | 1.4796 | air | asphere |
| 3 | 8.8272 | 1.6011 | 1.82114 / 24.06 | element 2, asphere |
| 4 | 18.7944 | d4 | air | asphere |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.6767 | 2.0886 | 1.497 / 81.54 | element 3, asphere |
| 7 | -6.7262 | 0.7069 | air | asphere |
| 8 | -3.9732 | 1.4401 | 1.58393 / 30.21 | element 4, asphere |
| 9 | -9.3454 | d9 | air | asphere |
| 10 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.3164E-04 | 0 |
| 2 | 0 | -5.3057E-04 | 3.3686E-05 |
| 3 | 0 | -7.5233E-04 | 2.8971E-05 |
| 4 | 0 | -5.1461E-04 | 1.211E-05 |
| 6 | 0 | -4.1026E-04 | -5.9764E-05 |
| 7 | 0 | 2.7551E-03 | 4.706E-05 |
| 8 | 0 | 1.163E-02 | -3.4684E-05 |
| 9 | 0 | 7.6508E-03 | 1.2631E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.001 | mm | 0.024 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.9974 | mm | 0.048 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.9434 | mm | 0.0718 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
