# Zoom lens, 13 elements, 5.168 to 24.98 mm, f/3.85 to 4.9

- lens: US8203799B2/example-12
- source: US8203799B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.168 to 24.98
- f_number: 3.85 to 4.9
- half_field_deg: 40.2 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 13 elements and 11 aspheric surfaces.
The focal length is 5.168 to 24.98 mm at f/3.85 to 4.9, with a half field of 40.2 to 8.7 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.16807 | 3.8491 | 40.2 | 0.50976 | 14.50965 | 3.55819 | 2.47317 |
| 2 | 11.09828 | 4.8811 | 18.8 | 4.26794 | 7.81403 | 3.08303 | 6.16095 |
| 3 | 24.97964 | 4.9 | 8.7 | 9.52443 | 1.00035 | 0.76752 | 9.7578 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.4006 | 1 | 2.0017 / 20.6 | element 1, asphere |
| 2 | 28.6212 | 1 | air | asphere |
| 3 | infinity | 9 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 10.7728 | 0.1 | 1.63387 / 23.38 | element 2, asphere |
| 6 | 13.2141 | 3.5 | 1.7432 / 49.34 | element 3, asphere |
| 7 | -19.2598 | d7 | air | asphere |
| 8 | 50.8795 | 0.5 | 2.0033 / 28.27 | element 4 |
| 9 | 5.8104 | 1.9 | air |  |
| 10 | -371.6962 | 0.6 | 1.53071 / 55.69 | element 5, asphere |
| 11 | 10.2078 | 0.6 | 1.763 / 15.8 | element 6, asphere |
| 12 | 16.0684 | 0.15 | air | asphere |
| 13 | 13.1529 | 1.3 | 1.94595 / 17.98 | element 7 |
| 14 | 44.9015 | d14 | air |  |
| 15 | infinity | -0.3 | air | stop |
| 16 | 8.8165 | 2.6 | 1.8061 / 40.92 | element 8, asphere |
| 17 | -10.3548 | 0.15 | air | asphere |
| 18 | -26.2808 | 1.6 | 1.7432 / 49.34 | element 9 |
| 19 | -8.6692 | 0.5 | 1.94595 / 17.98 | element 10 |
| 20 | -215.4425 | d20 | air |  |
| 21 | 9.9165 | 0.6 | 1.7725 / 49.6 | element 11 |
| 22 | 4.0437 | d22 | air |  |
| 23 | -128.1582 | 0.5 | 1.94595 / 17.98 | element 12 |
| 24 | 11.9548 | 3 | 1.58313 / 59.38 | element 13 |
| 25 | -5.3287 | 2.1799 | air | asphere |
| 26 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.40332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 2.856 | 1.8714E-04 | 0 | 0 |
| 2 | -38.3865 | 2.0376E-04 | 0 | 0 |
| 5 | 0 | -3.1212E-04 | 1.1835E-06 | -1.7089E-09 |
| 6 | 0.0148 | 1.2707E-04 | -4.9915E-08 | -8.325E-08 |
| 7 | 0 | 3.7661E-05 | 9.8786E-08 | -1.8127E-09 |
| 10 | 0 | -1.2807E-03 | -1.7246E-05 | 3.7853E-07 |
| 11 | 0 | -3.3865E-04 | 0 | 0 |
| 12 | 0 | -1.1217E-03 | 7.2681E-07 | 5.7064E-07 |
| 16 | 0.2986 | -1.97E-04 | 1.1517E-05 | -1.4583E-06 |
| 17 | 0.7439 | 6.6763E-04 | -3.9796E-06 | 0 |
| 25 | -0.3518 | 1.2408E-03 | -5.1476E-05 | 1.0582E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.16807 | mm | 0.0207 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40332 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.2 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 11.09828 | mm | 0.0444 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.22738 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.8 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 24.97964 | mm | 0.0999 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.40298 | mm | 0.0125 | printed | TABLE-US-00012 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.7 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
