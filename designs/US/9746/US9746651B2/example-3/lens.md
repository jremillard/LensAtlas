# Zoom lens, 18 elements, 1 to 20.003 mm, f/1.6 to 4.71

- lens: US9746651B2/example-3
- source: US9746651B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 20.003
- f_number: 1.6 to 4.71
- half_field_deg: 18.58 to 1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system and camera system". It has 18 elements and 6 aspheric surfaces. The focal length is 1 to
20.003 mm at f/1.6 to 4.71, with a half field of 18.58 to 1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.0002 | 1.60125 | 18.5847 | 0.0639 | 3.0712 | 0.1148 | 1.136 | 0.2543 |
| 2 | 4.4727 | 3.60835 | 4.4258 | 1.9037 | 1.2314 | 0.1148 | 1.0567 | 0.3336 |
| 3 | 20.0029 | 4.7073 | 0.9966 | 2.5225 | 0.2657 | 0.4617 | 0.1019 | 1.2884 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.2737 | 0.1723 | 1.80518 / 25.5 | element 1 |
| 2 | 5.0675 | 0.0011 | 1.56732 / 42.8 | element 2 |
| 3 | 5.0675 | 0.6734 | 1.437 / 95.1 | element 3 |
| 4 | -27.4784 | 0.023 | air |  |
| 5 | 3.984 | 0.5769 | 1.497 / 81.6 | element 4 |
| 6 | 16.6622 | 0.023 | air |  |
| 7 | 3.0348 | 0.471 | 1.59282 / 68.6 | element 5 |
| 8 | 5.8882 | d8 | air |  |
| 9 | 3.327 | 0.0804 | 2.00069 / 25.5 | element 6 |
| 10 | 1.0428 | 0.472 | air |  |
| 11 | -2.6494 | 0.0689 | 1.85135 / 40.1 | element 7, asphere |
| 12 | 7.5011 | 0.0115 | air | asphere |
| 13 | 3.045 | 0.4487 | 1.95906 / 17.5 | element 8 |
| 14 | -1.6662 | 0.0011 | 1.56732 / 42.8 | element 9 |
| 15 | -1.6662 | 0.0574 | 1.881 / 40.1 | element 10 |
| 16 | 24.4151 | d16 | air |  |
| 17 | -2.7096 | 0.9166 | 1.59201 / 67 | element 11, asphere |
| 18 | -1.3893 | d18 | air |  |
| 19 | infinity | 0.2018 | air | stop |
| 20 | -4.75 | 0.3346 | 1.4971 / 81.6 | element 12 |
| 21 | -1.2841 | 0.023 | air | asphere |
| 22 | -1.7576 | 0.0894 | 2.001 / 29.1 | element 13 |
| 23 | 2.5681 | 0.0011 | 1.56732 / 42.8 | element 14 |
| 24 | 2.5681 | 1.1199 | 1.497 / 81.6 | element 15 |
| 25 | -1.4424 | 0.023 | air |  |
| 26 | 3.5611 | 0.6915 | 1.73077 / 40.5 | element 16, asphere |
| 27 | -2.7471 | d27 | air | asphere |
| 28 | 3.0943 | 0.0574 | 1.8155 / 44.4 | element 17 |
| 29 | 0.8599 | d29 | air |  |
| 30 | 1.2574 | 0.0699 | 2.001 / 29.1 | element 18 |
| 31 | 1.159 | 0.1792 | air |  |
| 32 | infinity | 0.1723 | 1.5168 / 64.2 |  |
| 33 | infinity | 0.4583 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 6.40725E-02 | -3.02682E-02 | -1.29522E-02 |
| 12 | 0 | 4.89393E-02 | -1.27823E-02 | -2.79861E-02 |
| 17 | 0 | -1.697E-01 | -5.4622E-03 | -1.32632E-01 |
| 21 | 0 | 1.30869E-01 | 0 | 0 |
| 26 | 0 | 1.76394E-03 | -2.2085E-03 | -4.28387E-04 |
| 27 | 0 | 2.01845E-02 | -7.59559E-03 | 8.54458E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.0002 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 18.5847 deg, position 1 | 0.3543 | mm | 0.00709 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 4.4727 | mm | 0.0179 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.4258 deg, position 2 | 0.3543 | mm | 0.00709 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 20.0029 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.9966 deg, position 3 | 0.3543 | mm | 0.00709 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
