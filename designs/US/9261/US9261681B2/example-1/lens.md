# Zoom lens, 8 elements, 3.31 to 18.8 mm, f/2.88 to 6.08

- lens: US9261681B2/example-1
- source: US9261681B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.31 to 18.8
- f_number: 2.88 to 6.08
- half_field_deg: 44.91 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.31 to 18.8 mm
at f/2.88 to 6.08, with a half field of 44.91 to 11.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.31 | 2.88 | 44.91 | 16.15 | 0.62 | 1.5 | 3.89 |
| 2 | 11.16 | 4.48 | 19.14 | 1.98 | 8.44 | 3.48 | 3.88 |
| 3 | 18.8 | 6.08 | 11.65 | 0.58 | 6.39 | 16.52 | 2.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2940.699 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.543 | 2.54 | air | asphere |
| 3 | 10.119 | 1.43 | 2.14352 / 17.8 | element 2 |
| 4 | 18.277 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 6.746 | 1.77 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -557.913 | 0.2 | air | asphere |
| 8 | 7.155 | 0.89 | 1.497 / 81.5 | element 4 |
| 9 | 24.219 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 4.892 | 0.99 | air |  |
| 11 | -30.288 | 1.02 | 1.55332 / 71.7 | element 6 |
| 12 | -5.89 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 23.136 | 0.7 | 1.48749 / 70.2 | element 7 |
| 15 | 11.048 | d15 | air |  |
| 16 | 19.158 | 1.68 | 1.58313 / 59.4 | element 8 |
| 17 | -22.2 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 151338 | -1.33516E-04 | 3.51307E-06 | -5.01105E-08 | 2.20144E-10 |
| 2 | -1.72475 | 9.94393E-04 | -1.46006E-05 | 3.45252E-07 | -6.58326E-09 |
| 6 | -0.255243 | -2.33933E-04 | -1.78897E-05 | 1.09226E-06 | -2.27316E-07 |
| 7 | 18225.9 | 4.90919E-04 | -1.22588E-05 | 2.72619E-07 | -2.89005E-07 |
| 12 | 0.131694 | -6.89502E-05 | -3.6168E-05 | 7.53195E-07 | 1.75191E-07 |
| 17 | 6.83058 | 6.15048E-04 | -3.47958E-05 | 1.53231E-06 | -2.54684E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.31 | mm | 0.0132 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.91 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.16 | mm | 0.0446 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.14 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 18.8 | mm | 0.0752 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.65 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.79876), `ih_3` (calculated 3.99445): the printed height
  is that without distortion.
