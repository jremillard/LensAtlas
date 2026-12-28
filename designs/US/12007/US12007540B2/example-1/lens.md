# Zoom lens, 17 elements, 72.159 to 291.5 mm, f/4.11 to 5.78

- lens: US12007540B2/example-1
- source: US12007540B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.159 to 291.5
- f_number: 4.11 to 5.78
- half_field_deg: 10.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 2 aspheric surfaces. The focal length is 72.159 to 291.5 mm at f/4.11 to 5.78, with a
half field of 10.8 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.159 | 4.11 | 10.8 | 2.002 | 19.161 | 13.213 | 3.184 | 2.531 |
| 2 | 127.952 | 5.03 | 6.2 | 23.035 | 7.113 | 6.588 | 9.809 | 14.33 |
| 3 | 291.5 | 5.78 | 2.8 | 70.279 | 1.535 | 14.72 | 1.677 | 33.066 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.11324 | 2 | 1.91082 / 35.25 | element 1 |
| 2 | 80.45669 | 5.494 | 1.48749 / 70.44 | element 2 |
| 3 | 1707.06732 | 0.15 | air |  |
| 4 | 91.53278 | 5.457 | 1.48749 / 70.44 | element 3 |
| 5 | -1030.38281 | d5 | air |  |
| 6 | 71.26382 | 1 | 1.804 / 46.53 | element 4 |
| 7 | 34.28371 | 5.375 | 1.618 / 63.33 | element 5 |
| 8 | -124.58862 | 3.236 | air |  |
| 9 | -391.95842 | 1.01 | 1.804 / 46.53 | element 6 |
| 10 | 16.15313 | 4.46 | 1.84666 / 23.78 | element 7 |
| 11 | 37.05858 | 3.824 | air |  |
| 12 | -32.23284 | 1 | 1.83481 / 42.74 | element 8 |
| 13 | -688.18529 | d13 | air |  |
| 14 | 36.07185 | 4.37 | 1.51633 / 64.06 | element 9, asphere |
| 15 | -179.85406 | 0.15 | air | asphere |
| 16 | 40.96697 | 1 | 1.71736 / 29.52 | element 10 |
| 17 | 21.67391 | 7.01 | 1.497 / 81.54 | element 11 |
| 18 | -44.26074 | 2.005 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 26.77188 | 1 | 1.83481 / 42.74 | element 12 |
| 21 | 17.82445 | 4.633 | 1.5168 / 64.2 | element 13 |
| 22 | 1923.26341 | d22 | air |  |
| 23 | 41.54363 | 1 | 1.804 / 46.53 | element 14 |
| 24 | 13.17343 | 2.259 | air |  |
| 25 | -171.69805 | 1.01 | 1.5168 / 64.2 | element 15 |
| 26 | 11.68002 | 2.96 | 1.65412 / 39.68 | element 16 |
| 27 | 60.72843 | d27 | air |  |
| 28 | -65.65681 | 2.746 | 1.56732 / 42.82 | element 17 |
| 29 | -31.49866 | 33.181 | air |  |
| 30 | infinity | 2.85 | 1.54763 / 54.99 |  |
| 31 | infinity | 1.139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -3.627654E-06 | 1.4623254E-07 | -6.0012482E-09 | 8.343977E-10 | 3.5870086E-11 | -7.1670975E-12 | -2.5507058E-14 |
| 15 | 0 | 8.8940965E-06 | 1.9637941E-07 | -2.432336E-08 | 2.7179316E-09 | 5.0088597E-12 | -1.2343474E-11 | 1.5417634E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.159 | mm | 0.289 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 127.952 | mm | 0.512 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 291.5 | mm | 1.17 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
