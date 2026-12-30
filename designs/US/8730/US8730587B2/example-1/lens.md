# Zoom lens, 13 elements, 4.143 to 47.02 mm, f/1.83 to 2.84

- lens: US8730587B2/example-1
- source: US8730587B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.143 to 47.02
- f_number: 1.83 to 2.84
- half_field_deg: 37.7 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 5 aspheric surfaces. The focal length is 4.143 to 47.02 mm at f/1.83
to 2.84, with a half field of 37.7 to 3.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.14288 | 1.8316 | 37.7 | 0.7 | 28.277 | 19.16483 | 1.97117 |
| 2 | 13.932 | 2.258 | 11.9 | 17.80941 | 11.17465 | 12.60927 | 8.52073 |
| 3 | 47.0196 | 2.8447 | 3.5 | 27.17715 | 1.79985 | 6.8054 | 14.3306 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.1523 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 32.6 | 9.3 | 1.497 / 81.55 | element 2 |
| 3 | 600 | 0.15 | air |  |
| 4 | 32.822 | 5.6 | 1.72916 / 54.68 | element 3 |
| 5 | 110 | d5 | air |  |
| 6 | 150 | 1.1 | 1.7725 / 49.62 | element 4 |
| 7 | 6.8228 | 4.6938 | air |  |
| 8 | -17.6865 | 1.1 | 1.53368 / 55.9 | element 5, asphere |
| 9 | -200 | 0.3922 | air | asphere |
| 10 | -27.0451 | 1 | 1.59282 / 68.62 | element 6 |
| 11 | 28.3556 | 2.5 | 1.94594 / 17.98 | element 7 |
| 12 | -81.3172 | d12 | air |  |
| 13 | infinity | 0.7 | air | stop |
| 14 | 11.6202 | 3.2 | 1.53368 / 55.9 | element 8, asphere |
| 15 | -19.73 | 0.2 | air | asphere |
| 16 | 35.8407 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 12.8354 | d17 | air |  |
| 18 | 22.98 | 3.4 | 1.762 / 40.26 | element 10 |
| 19 | -37.4988 | 0.15 | air |  |
| 20 | 13.6117 | 3.9 | 1.58313 / 59.37 | element 11 |
| 21 | -24.5294 | 0.7 | 1.80518 / 25.43 | element 12 |
| 22 | 12.9572 | d22 | air |  |
| 23 | 21.2494 | 2 | 1.53368 / 55.9 | element 13 |
| 24 | -36.3228 | 2.7 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.3 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.4964 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.3796E-04 | -3.4249E-06 | 7.1817E-10 |
| 9 | 0 | -2.7228E-04 | -4.6717E-06 | 3.7336E-08 |
| 14 | 0 | -1.1404E-04 | -1.0637E-06 | 5.9473E-10 |
| 15 | 0 | 7.6388E-05 | -9.1278E-07 | 0 |
| 24 | 0 | 2.9911E-04 | -9.6034E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.14288 | mm | 0.0166 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49641 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.7 deg, position 1 | 3 | mm | 0.06 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.932 | mm | 0.0557 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 47.0196 | mm | 0.188 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
