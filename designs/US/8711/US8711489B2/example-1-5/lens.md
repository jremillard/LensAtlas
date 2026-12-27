# Zoom lens, 11 elements, 12.242 to 48.982 mm, f/3.57 to 6.43

- lens: US8711489B2/example-1-5
- source: US8711489B2
- example: Numerical Example 1-5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.242 to 48.982
- f_number: 3.57 to 6.43
- half_field_deg: 44.87 to 12.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 11 elements and 6 aspheric
surfaces. The focal length is 12.242 to 48.982 mm at f/3.57 to 6.43, with a half field of 44.87 to
12.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.242 | 3.57 | 44.865 | 5.4462 | 30.9699 | 2 | 9.9696 | 12.5 |
| 2 | 24.478 | 4.79 | 23.905 | 7.265 | 13.586 | 5.5238 | 23.3058 | 11.2051 |
| 3 | 48.982 | 6.43 | 12.23 | 5.6269 | 1.4422 | 17.4737 | 25.8429 | 10.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.8842 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 15.5188 | 8 | air |  |
| 3 | 100 | 1.5 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 14.4535 | 4.34 | air | asphere |
| 5 | 23.7733 | 4.5 | 1.84666 / 23.78 | element 3 |
| 6 | 188.0989 | d6 | air |  |
| 7 | -30.9233 | 0.8 | 1.83481 / 42.71 | element 4 |
| 8 | 233.918 | 1.5 | 1.84666 / 23.78 | element 5 |
| 9 | -310.2906 | d9 | air |  |
| 10 | 15.7662 | 3.57 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -49.3865 | 1.5 | air | asphere |
| 12 | infinity | 1 | air | stop |
| 13 | 42.8599 | 2.58 | 1.48749 / 70.23 | element 7 |
| 14 | 424.6663 | 0.8 | 1.90366 / 31.32 | element 8 |
| 15 | 10.4753 | 3.9 | 1.48749 / 70.23 | element 9 |
| 16 | -20.1406 | d16 | air |  |
| 17 | -262.4056 | 0.8 | 1.6935 / 53.21 | element 10, asphere |
| 18 | 20.4782 | d18 | air | asphere |
| 19 | -125.3414 | 3 | 1.92286 / 18.9 | element 11 |
| 20 | -34.444 | d20 | air |  |
| 21 | infinity | 4.08 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 32.2556 | 4.0016E-05 | -3.4885E-07 | 5.8864E-10 | 2.4294E-12 | -8.0532E-15 |
| 4 | -0.7597 | 3.5415E-05 | -2.7107E-07 | -2.8882E-09 | 2.739E-11 | -6.8676E-14 |
| 10 | -0.4685 | -7.0899E-06 | 7.3547E-08 | 3.4418E-10 | 4.2625E-12 | 0 |
| 11 | -1.1167 | 4.1136E-05 | 3.8178E-09 | -1.2688E-10 | 8.8706E-12 | 0 |
| 17 | 553.4829 | 2.1089E-04 | -1.5222E-05 | 8.5645E-07 | -2.6209E-08 | 3.0811E-10 |
| 18 | 4.8168 | 1.6472E-04 | -1.6077E-05 | 8.1995E-07 | -2.3975E-08 | 2.6635E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.242 | mm | 0.049 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.94 | mm | 0.0638 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.865 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.478 | mm | 0.0979 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 15.94 | mm | 0.0638 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.982 | mm | 0.196 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 15.94 | mm | 0.0638 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_2`
  (calculated 16.0309), `bf_3` (calculated 15.3272). The patent means something else, or the number
  was misread.
