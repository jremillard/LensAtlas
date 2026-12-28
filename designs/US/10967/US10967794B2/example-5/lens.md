# Zoom lens, 10 elements, 2.35 to 4.481 mm, f/3 to 3.78

- lens: US10967794B2/example-5
- source: US10967794B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.35 to 4.481
- f_number: 3 to 3.78
- half_field_deg: 72 to 36.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device having zoom lens system, and vehicle having imaging device". It has 10
elements and 5 aspheric surfaces. The focal length is 2.35 to 4.481 mm at f/3 to 3.78, with a half
field of 72 to 36.01 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 2.3504 | 3.0015 | 72 | 3.253 | 2.02 |
| 2 | 4.4811 | 3.78383 | 36.01 | 0.3 | 4.973 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.8494 | 1 | 1.8042 / 46.5 | element 1 |
| 2 | 3.6238 | 2.6457 | air |  |
| 3 | -16.4751 | 0.7 | 1.8047 / 41 | element 2, asphere |
| 4 | 3.331 | 0.1494 | air | asphere |
| 5 | 3.7163 | 0.9625 | 1.92286 / 20.9 | element 3 |
| 6 | 8.9555 | d6 | air |  |
| 7 | 4.6271 | 0.688 | 2.00069 / 25.5 | element 4 |
| 8 | -64.73 | 0.2677 | air |  |
| 9 | infinity | 0.2677 | air | stop |
| 10 | 10.8236 | 1.5476 | 1.684 / 31.3 | element 5, asphere |
| 11 | -2.1089 | 0.005 | 1.56732 / 42.8 | element 6 |
| 12 | -2.1089 | 0.3 | 2.00272 / 19.3 | element 7 |
| 13 | 5.7953 | 0.3439 | air |  |
| 14 | 11.95 | 1.7317 | 1.62041 / 60.3 | element 8 |
| 15 | -3.6045 | 0.2845 | air |  |
| 16 | 5.6344 | 1 | 1.84666 / 23.8 | element 9 |
| 17 | 11.9495 | d17 | air |  |
| 18 | 39.5705 | 0.8 | 1.52996 / 55.8 | element 10, asphere |
| 19 | 9.7258 | 0.8524 | air | asphere |
| 20 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.27472E-03 | 4.49639E-04 | -1.56421E-05 | 3.34798E-08 |
| 4 | 0 | -3.59758E-03 | 3.19579E-04 | 1.88341E-06 | 4.17795E-06 |
| 10 | 0 | -8.54935E-04 | 4.91496E-04 | -2.83361E-05 | -8.00107E-05 |
| 18 | 0 | -2.53677E-02 | 1.2447E-03 | 1.55834E-04 | -9.14708E-06 |
| 19 | 0 | -2.80105E-02 | 1.84426E-03 | 8.35264E-05 | 5.03781E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.3504 | mm | 0.0094 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 72.0 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 4.4811 | mm | 0.0179 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 36.01 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
