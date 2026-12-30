# Zoom lens, 11 elements, 6.055 to 29.957 mm, f/3.57 to 5.9

- lens: US8446678B2/example-3
- source: US8446678B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.055 to 29.957
- f_number: 3.57 to 5.9
- half_field_deg: 36.7 to 18.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 11 elements and 8 aspheric surfaces. The focal
length is 6.055 to 29.957 mm at f/3.57 to 5.9, with a half field of 36.7 to 18.35 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05548 | 3.5665 | 36.7 | 0.50003 | 9.1621 | 9.52011 | 2.07348 | 4.38036 |
| 2 | 13.53321 | 4.6241 | 18.35 | 5.88301 | 3.8133 | 6.11522 | 5.14283 | 4.71375 |
| 3 | 29.95656 | 5.9 | 18.35 | 8.94381 | 0.71775 | 1.30566 | 12.98956 | 1.6787 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.4929 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 11.8604 | 2.8 | air |  |
| 3 | infinity | 10.8 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 13.1837 | 2.3 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -34.1727 | d6 | air | asphere |
| 7 | -316.4678 | 0.5 | 1.83481 / 42.71 | element 3 |
| 8 | 9.5184 | 1.3 | air |  |
| 9 | -16.5834 | 0.5 | 1.72916 / 54.68 | element 4, asphere |
| 10 | 15.7202 | 0.5 | 1.73 / 15 | element 5, asphere |
| 11 | 4390.5344 | d11 | air | asphere |
| 12 | 22.7499 | 0.8 | 1.51633 / 64.14 | element 6 |
| 13 | -41.8739 | 0.6 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 11.0409 | 2.5 | 1.83481 / 42.71 | element 7, asphere |
| 16 | -87.1887 | 0.15 | air | asphere |
| 17 | 8.3163 | 1.6 | 1.6968 / 55.53 | element 8 |
| 18 | -83.3582 | 0.5 | 2.00069 / 25.46 | element 9 |
| 19 | 6.5305 | d19 | air |  |
| 20 | 10.4612 | 1.6 | 1.5254 / 56.25 | element 10, asphere |
| 21 | -30.7284 | d21 | air |  |
| 22 | -34.9221 | 0.8 | 1.63259 / 23.27 | element 11 |
| 23 | 8.382 | 1.8 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.8013 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.0639 | -5.2118E-05 | -4.6746E-07 | -7.3018E-09 |
| 6 | 0.0542 | 4.8939E-06 | -4.5994E-07 | -4.8537E-10 |
| 9 | -0.0576 | -2.4174E-04 | -9.7041E-06 | 0 |
| 10 | -0.2467 | -4.8933E-04 | -2.2127E-05 | 0 |
| 11 | -0.3437 | -1.6342E-04 | 2.6262E-08 | 0 |
| 15 | -0.6088 | -1.1787E-04 | 9.9248E-06 | -9.4305E-07 |
| 16 | -0.4441 | -1.0911E-04 | 7.9543E-06 | -9.8771E-07 |
| 20 | 0.052 | -1.1624E-04 | -2.3382E-06 | -9.5638E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05548 | mm | 0.0242 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.80129 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 36.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.53321 | mm | 0.0541 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.77648 | mm | 0.00677 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 29.95656 | mm | 0.12 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.80031 | mm | 0.015 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
