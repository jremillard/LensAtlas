# Zoom lens, 12 elements, 4.63 to 135 mm, f/3.61 to 10

- lens: US9453990B2/example-1
- source: US9453990B2
- example: Example 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 135
- f_number: 3.61 to 10
- half_field_deg: 35.73 to 1.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.63 to 135 mm at f/3.61
to 10, with a half field of 35.73 to 1.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.61 | 35.73 | 0.71 | 17.58 | 0.68 | 1.67 | 7.81 |
| 2 | 20.68 | 5.55 | 10.61 | 13.37 | 4.98 | 4.2 | 2.25 | 15.48 |
| 3 | 135 | 10 | 1.64 | 26.18 | 0.45 | 9.95 | 22.89 | 0.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.634 | 0.8 | 1.90798 / 25.6 | element 1 |
| 2 | 23.816 | 3 | 1.49700 / 81.5 | element 2 |
| 3 | 285.980 | 0.1 | air |  |
| 4 | 26.539 | 2.2 | 1.71300 / 53.9 | element 3 |
| 5 | 156.038 | d5 | air |  |
| 6 | 3702.482 | 0.42 | 1.88300 / 40.8 | element 4 |
| 7 | 5.554 | 2.91 | air |  |
| 8 | -19.501 | 0.4 | 1.80400 / 46.6 | element 5 |
| 9 | 29.379 | 0.1 | air |  |
| 10 | 11.616 | 1.29 | 1.95906 / 17.5 | element 6 |
| 11 | 47.059 | d11 | air |  |
| 12 | 8.677 | 1.3 | 1.62263 / 58.2 | element 7, asphere |
| 13 | -21.504 | 1.65 | air | asphere |
| 14 | infinity | 0.75 | air | stop |
| 15 | 15.701 | 0.5 | 1.90798 / 25.6 | element 8 |
| 16 | 7.501 | 0.44 | air |  |
| 17 | -85.397 | 1.4 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -9.707 | d18 | air | asphere |
| 19 | -122.836 | 0.4 | 1.88300 / 40.8 | element 10 |
| 20 | 23.859 | d20 | air |  |
| 21 | 15.838 | 2.8 | 1.77250 / 49.6 | element 11 |
| 22 | -27.112 | 0.5 | 1.95906 / 17.5 | element 12 |
| 23 | -81.077 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 25 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 1.08383 | -3.60033E-04 | 2.52054E-05 | -9.60692E-07 | 4.5879E-07 |
| 13 | 0 | 4.73779E-04 | 6.00253E-05 | -5.23633E-06 | 8.15817E-07 |
| 17 | 0 | 1.21522E-03 | 1.54155E-04 | -1.94984E-05 | 2.18702E-06 |
| 18 | -8.00316 | -2.77078E-04 | 1.04005E-04 | -5.06667E-06 | 8.14801E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.33 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 20.68 | mm | 0.0827 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.33 | mm | 0.0103 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.61 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.33 | mm | 0.0675 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
