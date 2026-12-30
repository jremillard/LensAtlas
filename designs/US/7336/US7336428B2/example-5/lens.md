# Zoom lens, 9 elements, 4.03 to 18.388 mm, f/2.8 to 4.8

- lens: US7336428B2/example-5
- source: US7336428B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.03 to 18.388
- f_number: 2.8 to 4.8
- half_field_deg: 17.34 to 18.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 4 aspheric surfaces. The focal length is 4.03 to
18.388 mm at f/2.8 to 4.8, with a half field of 17.34 to 18.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 4.03 | 2.8 | 17.34 | 32.78 | 4.5 | 3.73 |
| 2 | 8.621 | 3.67 | 17.54 | 12.74 | 12.56 | 2.29 |
| 3 | 18.388 | 4.8 | 18.46 | 2.52 | 26.16 | 1.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.213 | 1.72 | 1.7725 / 49.6 | element 1 |
| 2 | 10.494 | 2.72 | air |  |
| 3 | 16.452 | 1.45 | 1.8061 / 40.92 | element 2 |
| 4 | 11.655 | 0.2 | 1.58913 / 61.14 | element 3 |
| 5 | 7.658 | 3.06 | air | asphere |
| 6 | 15.803 | 3.15 | 1.84666 / 23.78 | element 4 |
| 7 | 39.534 | d7 | air |  |
| 8 | infinity | 0.57 | air | stop |
| 9 | 18.599 | 1.77 | 1.7433 / 49.33 | element 5, asphere |
| 10 | -271.497 | 0.44 | air |  |
| 11 | 11.608 | 3.57 | 1.7725 / 49.6 | element 6 |
| 12 | 67.817 | 2.46 | 1.84666 / 23.78 | element 7 |
| 13 | 7.841 | 0.73 | air |  |
| 14 | 34.086 | 3.51 | 1.48749 / 70.23 | element 8 |
| 15 | -14.106 | d15 | air |  |
| 16 | 31.535 | 1.44 | 1.497 / 81.54 | element 9, asphere |
| 17 | -26.953 | d17 | air | asphere |
| 18 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.44 | air |  |
| 20 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.857 | -7.20658E-05 | -2.65051E-06 | 3.22678E-08 | -2.37139E-10 |
| 9 | -6.35 | 7.34191E-05 | -1.50741E-09 | -7.32193E-08 | 2.84738E-09 |
| 16 | 9.919 | -1.55031E-03 | 2.58262E-04 | -1.81102E-05 | 4.5895E-07 |
| 17 | 3.996 | -1.80199E-03 | 3.74853E-04 | -2.56321E-05 | 6.32924E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.03 | mm | 0.0161 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 17.34 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 8.621 | mm | 0.0345 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 18.388 | mm | 0.0736 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 1.23224). The
  patent means something else, or the number was misread.
