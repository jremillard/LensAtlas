# Zoom lens, 9 elements, 6.7 to 35.6 mm, f/4.75 to 8.14

- lens: US7859766B2/table-2
- source: US7859766B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.7 to 35.6
- f_number: 4.75 to 8.14
- half_field_deg: 30.04 to 6.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 9 elements and 2 aspheric surfaces. The focal length is 6.7 to 35.6 mm
at f/4.75 to 8.14, with a half field of 30.04 to 6.21 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 4.75 | 30.04 | 0.4 | 15.89 | 5.58 | 4.66 |
| 2 | 9.68 | 5.22 | 21.82 | 2.64 | 9.85 | 5.75 | 6.36 |
| 3 | 15.47 | 6.02 | 14.07 | 6.34 | 4.9 | 7.29 | 8.28 |
| 4 | 22.74 | 6.8 | 9.67 | 10.01 | 2.25 | 10.32 | 9.17 |
| 5 | 35.6 | 8.14 | 6.21 | 14.29 | 0.81 | 18.02 | 6.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.541 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 17.397 | 2.9 | 1.80400 / 46.6 | element 2 |
| 3 | 14437.816 | d3 | air |  |
| 4 | 41.120 | 0.7 | 1.88300 / 40.8 | element 3 |
| 5 | 6.544 | 3.1 | air |  |
| 6 | -21.290 | 0.5 | 1.69680 / 55.5 | element 4 |
| 7 | 78.509 | 0.4 | air |  |
| 8 | 13.223 | 1.4 | 1.92286 / 18.9 | element 5 |
| 9 | 37.291 | d9 | air |  |
| 10 | infinity | -0.3 | air | stop |
| 11 | 6.192 | 2 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -22.887 | 0.2 | air | asphere |
| 13 | 5.184 | 1.4 | 1.51742 / 52.4 | element 7 |
| 14 | 13.142 | 0.5 | 1.80518 / 25.4 | element 8 |
| 15 | 3.638 | 0.5 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 13.389 | 1.7 | 1.69680 / 55.5 | element 9 |
| 18 | 103.159 | d18 | air |  |
| 19 | infinity | 1 | 1.51633 / 64.1 | prism, filter or cover glass |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.583859 | -1.29515E-04 | -3.91259E-06 | 5.76005E-08 |
| 12 | -29.4728 | -1.42203E-04 | 5.17729E-07 | 2.36372E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.0268 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.68 | mm | 0.0387 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.82 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 15.47 | mm | 0.0619 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.0128 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.07 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 22.74 | mm | 0.091 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.5 | mm | 0.0114 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 9.67 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 35.6 | mm | 0.142 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 0.5 | mm | 0.0178 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 6.21 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
