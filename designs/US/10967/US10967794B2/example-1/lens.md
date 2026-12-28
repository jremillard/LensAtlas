# Zoom lens, 9 elements, 1.66 to 4.406 mm, f/4 to 6.24

- lens: US10967794B2/example-1
- source: US10967794B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.66 to 4.406
- f_number: 4 to 6.24
- half_field_deg: 101 to 36.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device having zoom lens system, and vehicle having imaging device". It has 9
elements and 5 aspheric surfaces. The focal length is 1.66 to 4.406 mm at f/4 to 6.24, with a half
field of 101 to 36.86 degrees. The table gives 2 positions.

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
| 1 | 1.6603 | 4.00183 | 101 | 4.4335 | 2.2844 |
| 2 | 4.406 | 6.24434 | 36.861 | 0.1004 | 6.6175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.848 | 1 | 2.001 / 29.1 | element 1 |
| 2 | 4.8438 | 3.5375 | air |  |
| 3 | -24.4986 | 0.7 | 1.80998 / 40.9 | element 2, asphere |
| 4 | 2.7725 | 1.0299 | air | asphere |
| 5 | 5.3323 | 0.6124 | 2.1042 / 17 | element 3 |
| 6 | 10.7142 | d6 | air |  |
| 7 | 6.988 | 0.475 | 1.84666 / 23.8 | element 4 |
| 8 | -10.6171 | 0.1 | air |  |
| 9 | infinity | 0.3651 | air | stop |
| 10 | 4.4189 | 1.4918 | 1.68893 / 31.1 | element 5, asphere |
| 11 | -1.9703 | 0.005 | 1.56732 / 42.8 | element 6 |
| 12 | -1.9703 | 0.7 | 2.00272 / 19.3 | element 7 |
| 13 | 5.0748 | 0.5938 | air |  |
| 14 | 6.097 | 1.7624 | 1.60311 / 60.7 | element 8 |
| 15 | -5.0607 | 0.1092 | air |  |
| 16 | 4.9262 | 1 | 2.00272 / 19.3 | element 9, asphere |
| 17 | 4.8544 | d17 | air | asphere |
| 18 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.4201E-03 | 2.122E-04 | -7.06042E-06 | 1.81078E-08 |
| 4 | -0.00183138 | -5.38722E-03 | 6.69074E-04 | -6.39084E-06 | -2.00828E-06 |
| 10 | 0 | 5.64426E-03 | -1.00646E-02 | 2.26343E-02 | -1.38613E-02 |
| 16 | -0.87892 | 3.45772E-03 | -8.57563E-04 | -3.31787E-05 | -3.6483E-06 |
| 17 | 0.951784 | 7.70165E-03 | -1.6549E-03 | -3.0358E-05 | 1.67798E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.6603 | mm | 0.00664 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 4.406 | mm | 0.0176 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 36.861 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.5662 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
