# Zoom lens, 8 elements, 5.1 to 24.47 mm, f/3.4 to 6.52

- lens: US9500841B2/example-5
- source: US9500841B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 24.47
- f_number: 3.4 to 6.52
- half_field_deg: 41.27 to 8.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 8 elements and 7 aspheric surfaces. The focal length is 5.1 to 24.47 mm at f/3.4
to 6.52, with a half field of 41.27 to 8.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.4 | 41.27 | 22.17 | 3.74 | 3.05 | 3.25 |
| 2 | 11.1 | 5.79 | 18.595 | 11.44 | 2.02 | 17.22 | 1.52 |
| 3 | 24.47 | 6.52 | 8.57 | 1 | 10.02 | 20.93 | 0.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.863 | 0.77 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 7.502 | 1.95 | air | asphere |
| 3 | infinity | 8.7 | 1.883 / 40.76 |  |
| 4 | infinity | 0.4 | air |  |
| 5 | -37.022 | 1.33 | 1.63493 / 23.9 | element 2, asphere |
| 6 | -15.121 | d6 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.996 | 2.73 | 1.497 / 81.61 | element 3, asphere |
| 9 | -20.559 | 0.1 | air | asphere |
| 10 | 8.318 | 2.4 | 1.52249 / 59.84 | element 4 |
| 11 | -22.894 | 0.5 | 1.883 / 40.76 | element 5 |
| 12 | 5.652 | 0.7 | air |  |
| 13 | 10.058 | 1.36 | 1.497 / 81.61 | element 6 |
| 14 | 889.586 | d14 | air |  |
| 15 | 19.572 | 0.8 | 1.52542 / 55.78 | element 7 |
| 16 | 9.077 | d16 | air |  |
| 17 | 17.377 | 2.09 | 1.52542 / 55.78 | element 8, asphere |
| 18 | -15 | d18 | air |  |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1.042 | 2.32644E-05 | 1.58835E-07 |
| 2 | -1.02 | 1.26305E-04 | 1.58835E-07 |
| 5 | 0 | 1.48852E-04 | 1.58835E-07 |
| 6 | 0 | 3.64996E-05 | 1.58835E-07 |
| 8 | -1.444 | 3.11175E-04 | 1.58835E-07 |
| 9 | 0 | 1.14588E-04 | -7.67453E-07 |
| 17 | 0 | -5.72695E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 41.27 deg, position 1 | 3.86 | mm | 0.0772 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 11.1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 24.47 | mm | 0.0979 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
