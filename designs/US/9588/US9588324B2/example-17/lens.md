# Zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-17
- source: US9588324B2
- example: Example 17, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.89 to 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 8 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.89 to 16.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d10 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 4.8 | 11.93 | 7.1 | 0.5 |
| 2 | 20.96 | 2.2 | 27.665 | 8.21 | 6.33 | 4.88 | 4.7 | 7.86 |
| 3 | 35.71 | 2.42 | 16.805 | 12.96 | 4.8 | 0.85 | 1 | 20.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.618 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 29.205 | 6.45 | 1.72916 / 54.68 | element 2 |
| 3 | 205.845 | d3 | air |  |
| 4 | -778.609 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 13.624 | 5.55 | air | asphere |
| 6 | 52 | 1.8 | 1.94595 / 17.98 | element 4 |
| 7 | 107.069 | d7 | air |  |
| 8 | -15.232 | 0.7 | 1.7432 / 49.34 | element 5, asphere |
| 9 | -339.259 | 1.68 | 1.92286 / 20.88 | element 6 |
| 10 | -32.126 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 16.916 | 6.63 | 1.7432 / 49.34 | element 7, asphere |
| 13 | -70.558 | 3.78 | air | asphere |
| 14 | 31.517 | 5.73 | 1.61772 / 49.81 | element 8 |
| 15 | -13.89 | 0.7 | 1.92286 / 20.88 | element 9 |
| 16 | 47.878 | 1.13 | air |  |
| 17 | 63.683 | 5.3 | 1.53071 / 55.69 | element 10, asphere |
| 18 | -17.946 | d18 | air | asphere |
| 19 | -69.75 | 3.01 | 1.92286 / 20.88 | element 11 |
| 20 | -21.079 | 1.48 | air |  |
| 21 | -18.252 | 0.8 | 1.85135 / 40.1 | element 12 |
| 22 | 183.245 | d22 | air | asphere |
| 23 | infinity | 4 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 2.21273E-05 | -2.85973E-08 | 1.08543E-11 |
| 5 | 0 | -6.17294E-06 | 8.78619E-08 | 0 |
| 8 | 0 | 7.7479E-06 | 3.81038E-08 | 0 |
| 12 | 0 | -9.99971E-06 | 6.1821E-09 | 5.25518E-11 |
| 13 | 0 | 2.65402E-05 | -2.45205E-08 | 0 |
| 17 | 0 | -4.85902E-05 | -2.59755E-07 | 0 |
| 18 | 0 | 8.54609E-05 | -2.67967E-07 | 4.65433E-09 |
| 22 | 0 | -2.71331E-05 | 1.85901E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | lens table of Example 17 in text.md |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 20.96 | mm | 0.0838 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
