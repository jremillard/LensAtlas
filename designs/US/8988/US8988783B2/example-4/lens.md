# Zoom lens, 14 elements, 12.24 to 39.2 mm, f/2.88

- lens: US8988783B2/example-4
- source: US8988783B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 39.2
- f_number: 2.88
- half_field_deg: 44.39 to 15.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 14 elements and 6 aspheric surfaces. The focal length is 12.24 to 39.2 mm at
f/2.88, with a half field of 44.39 to 15.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 2.88 | 44.39 | 0.9821 | 20.3546 | 1.5 | 6.2198 |
| 2 | 21.83 | 2.88 | 26.575 | 5.0058 | 6.714 | 7.1013 | 10.7835 |
| 3 | 39.2 | 2.88 | 15.025 | 26.4528 | 1.0026 | 11.4467 | 13.6202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.1051 | 2.4 | 1.92286 / 18.9 | element 1 |
| 2 | 43.3094 | 7.144 | 1.788 / 47.37 | element 2 |
| 3 | 189.346 | d3 | air |  |
| 4 | 196.1239 | 1.5 | 1.7432 / 49.29 | element 3, asphere |
| 5 | 12.5 | 8.295 | air | asphere |
| 6 | -23.1998 | 1.2 | 1.497 / 81.54 | element 4 |
| 7 | 23.1732 | 4.491 | 1.84666 / 23.78 | element 5 |
| 8 | -64.5591 | 1.555 | air |  |
| 9 | -22.5326 | 1.1 | 2.00069 / 25.46 | element 6 |
| 10 | -42.2763 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 28.6099 | 3.896 | 1.58313 / 59.38 | element 7, asphere |
| 13 | -149.8082 | 3.53 | air | asphere |
| 14 | 75.1445 | 4.091 | 1.497 / 81.54 | element 8 |
| 15 | -32.4822 | 0.15 | air |  |
| 16 | 43.0742 | 1 | 1.80518 / 25.42 | element 9 |
| 17 | 16.0902 | 8.254 | 1.497 / 81.54 | element 10 |
| 18 | -25.9149 | d18 | air | asphere |
| 19 | 231.2549 | 0.92 | 1.8061 / 40.88 | element 11, asphere |
| 20 | 13.3156 | 1.736 | 1.94595 / 17.98 | element 12 |
| 21 | 18.103 | d21 | air |  |
| 22 | 59.1969 | 1.8 | 1.92286 / 18.9 | element 13 |
| 23 | 40.2475 | 5.903 | 1.64 / 60.08 | element 14 |
| 24 | -33.2831 | 13.4609 | air |  |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.5174E-05 | -4.1276E-08 | -2.7763E-12 | 1.5368E-13 |
| 5 | 0.0466 | -2.8486E-07 | -4.267E-08 | 1.2852E-09 | -1.1918E-11 |
| 12 | -1.4129 | -1.6864E-06 | 5.9052E-08 | -1.2963E-09 | -1.7099E-12 |
| 13 | 0 | 3.2969E-05 | 3.0465E-08 | -1.2082E-09 | -2.6665E-12 |
| 18 | -1.1239 | 4.4785E-06 | 5.3666E-09 | 3.0467E-11 | 3.5774E-13 |
| 19 | 0 | -5.4311E-06 | 2.4674E-08 | 7.9285E-10 | -6.387E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.39 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 21.83 | mm | 0.0873 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.575 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 39.2 | mm | 0.157 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.025 deg, position 3 | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
