# Zoom lens, 7 elements, 3.203 to 9.596 mm, f/2.8 to 5.55

- lens: US8203799B2/example-6
- source: US8203799B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.203 to 9.596
- f_number: 2.8 to 5.55
- half_field_deg: 38.6 to 12.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 7 elements and 7 aspheric surfaces.
The focal length is 3.203 to 9.596 mm at f/2.8 to 5.55, with a half field of 38.6 to 12.9 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 3.20257 | 2.8 | 38.6 | 5.19993 | 0.70568 | 1.74309 |
| 2 | 5.53312 | 3.7911 | 21.8 | 2.0916 | 3.1974 | 1.41071 |
| 3 | 9.59604 | 5.5507 | 12.9 | 0.31355 | 6.50579 | 0.80321 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.9751 | 0.5 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 6.5289 | 0.25 | 1.7629 / 15.8 | element 2, asphere |
| 3 | 8.2211 | d3 | air | asphere |
| 4 | infinity | -0.2158 | air | stop |
| 5 | 1.8751 | 1 | 1.53071 / 55.69 | element 3, asphere |
| 6 | 10.1366 | 0.1 | 1.7629 / 15.8 | element 4 |
| 7 | 4.8643 | 0.5 | 1.53071 / 55.69 | element 5, asphere |
| 8 | 6.702 | d8 | air | asphere |
| 9 | -17.4168 | 0.9 | 1.53071 / 55.69 | element 6 |
| 10 | -2.4719 | d10 | air | asphere |
| 11 | -2.4149 | 0.4 | 1.53071 / 55.69 | element 7, conic |
| 12 | 1263.6385 | 0.2 | air |  |
| 13 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.31705 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 3.9252 | 4.8716E-04 | 2.6521E-04 | -7.1478E-06 |
| 2 | -0.2103 | 5.002E-03 | -2.4714E-03 | 3.4076E-04 |
| 3 | -0.0579 | -1.093E-03 | -2.9466E-04 | 1.1953E-04 |
| 5 | -1.8881 | 3.7799E-02 | 1.8373E-03 | 0 |
| 7 | -0.3998 | -6.0162E-03 | 2.8044E-02 | -2.4492E-02 |
| 8 | 2.1715 | 4.9777E-02 | -7.5507E-04 | 1.1901E-02 |
| 10 | -4.7623 | -2.2119E-02 | 3.2295E-03 | -2.3192E-04 |
| 11 | -1.4721 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.20257 | mm | 0.0128 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.31705 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.6 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 5.53312 | mm | 0.0221 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.32127 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.8 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 9.59604 | mm | 0.0384 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.3197 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.9 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
