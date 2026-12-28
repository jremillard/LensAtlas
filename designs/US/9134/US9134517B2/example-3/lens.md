# Zoom lens, 15 elements, 12.62 to 121.77 mm, f/4.01 to 6.36

- lens: US9134517B2/example-3
- source: US9134517B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.62 to 121.77
- f_number: 4.01 to 6.36
- half_field_deg: 45.69 to 5.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 15 elements and 7 aspheric surfaces. The focal length is 12.62 to 121.77 mm at f/4.01
to 6.36, with a half field of 45.69 to 5.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 12.62 | 4.01 | 45.69 | 0.88 | 25.48 | 2.83 | 6.09 |
| 2 | 39.2 | 5.27 | 15.57 | 19.1 | 10.68 | 6.29 | 19.19 |
| 3 | 121.77 | 6.36 | 5.12 | 36.95 | 0.3 | 13.52 | 22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.2 | 2.00069 / 25.46 | element 1 |
| 2 | 50.93 | 3.15 | 1.497 / 81.61 | element 2 |
| 3 | 78.946 | 0.29 | air |  |
| 4 | 61.534 | 3.81 | 1.72916 / 54.68 | element 3 |
| 5 | 383.781 | 0.3 | air |  |
| 6 | 45.278 | 3.7 | 1.6516 / 58.55 | element 4 |
| 7 | 143.253 | d7 | air |  |
| 8 | 588.995 | 1 | 1.88202 / 37.22 | element 5, asphere |
| 9 | 10.902 | 5.02 | air | asphere |
| 10 | -30 | 1 | 1.883 / 40.76 | element 6 |
| 11 | -174.262 | 0.3 | air |  |
| 12 | 68.293 | 2.86 | 1.94595 / 17.98 | element 7 |
| 13 | -33.4 | 0.68 | air |  |
| 14 | -23 | 1 | 1.88202 / 37.22 | element 8 |
| 15 | -63.425 | d15 | air | asphere |
| 16 | 12.933 | 3.18 | 1.58313 / 59.38 | element 9, asphere |
| 17 | -65.666 | 1 | air | asphere |
| 18 | infinity | 2 | air | stop |
| 19 | 19.661 | 1 | 1.90366 / 31.32 | element 10 |
| 20 | 8.278 | 3.83 | 1.48749 / 70.23 | element 11 |
| 21 | -30.597 | d21 | air |  |
| 22 | 431.714 | 1 | 1.52542 / 55.78 | element 12, asphere |
| 23 | 12.418 | d23 | air | asphere |
| 24 | -56.046 | 3.56 | 1.497 / 81.61 | element 13 |
| 25 | -19.695 | 0.3 | air |  |
| 26 | -82.936 | 1 | 1.90366 / 31.32 | element 14 |
| 27 | 989.114 | 3.04 | 1.497 / 81.61 | element 15 |
| 28 | -40 | 12.34 | air |  |
| 29 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.74904E-05 | -9.35426E-08 | 1.48532E-10 |
| 9 | 0.08 | 5.18402E-07 | -2.49219E-08 | -9.25312E-10 |
| 15 | 0 | -1.60054E-05 | -4.62673E-08 | -5.5659E-10 |
| 16 | -1.035 | 2.54138E-05 | 1.62408E-07 | 1.26002E-10 |
| 17 | 0 | 4.37606E-05 | 0 | 0 |
| 22 | 0 | -1.31531E-04 | 0 | 0 |
| 23 | 0 | -9.70573E-05 | -6.06344E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.62 | mm | 0.0505 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.69 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 39.2 | mm | 0.157 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.57 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 121.77 | mm | 0.487 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.12 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
