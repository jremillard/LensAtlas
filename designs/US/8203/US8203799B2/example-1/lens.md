# Zoom lens, 6 elements, 6.308 to 17.688 mm, f/3.07 to 5.8

- lens: US8203799B2/example-1
- source: US8203799B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.308 to 17.688
- f_number: 3.07 to 5.8
- half_field_deg: 33.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 6 elements and 7 aspheric surfaces.
The focal length is 6.308 to 17.688 mm at f/3.07 to 5.8, with a half field of 33.9 to 12 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.30809 | 3.0661 | 33.9 | 8.7843 | 2.8732 | 2.1592 |
| 2 | 9.87135 | 4.0008 | 20.7 | 4.19463 | 5.89577 | 1.9891 |
| 3 | 17.68758 | 5.797 | 12 | 0.3 | 11.90696 | 2.00744 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.5728 | 0.658 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 11.1442 | 0.35 | 1.63494 / 23.22 | element 2 |
| 3 | 17 | 0.5626 | 1.53071 / 55.69 | element 3 |
| 4 | 7.3557 | d4 | air | asphere |
| 5 | 4.1406 | 1.2 | 1.85135 / 40.1 | element 4, asphere |
| 6 | -52.5261 | 0.1 | air | asphere |
| 7 | infinity | 0.2 | air | stop |
| 8 | 5.4685 | 1.2 | 2.10223 / 16.77 | element 5, asphere |
| 9 | 2.4859 | d9 | air | asphere |
| 10 | 7677.9947 | 2.1 | 1.7432 / 49.34 | element 6 |
| 11 | -7.2342 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.54771 / 62.84 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.40032 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1 | -1.8269E-03 | 6.1109E-05 | -9.3256E-07 |
| 4 | -1.349 | -2.1941E-03 | 9.945E-05 | -2.0299E-06 |
| 5 | -2.0914 | 5.599E-03 | -9.2419E-05 | 1.9178E-04 |
| 6 | -1 | 6.3593E-03 | -4.5597E-04 | 3.7058E-04 |
| 8 | 0 | -2.3424E-03 | 0 | 0 |
| 9 | -0.9339 | -1.5504E-03 | 1.0578E-03 | -2.0001E-04 |
| 11 | -5.265 | -7.0517E-04 | 7.4408E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.30809 | mm | 0.0252 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40032 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.9 deg, position 1 | 3.82 | mm | 0.0764 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.87135 | mm | 0.0395 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.40051 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.7 deg, position 2 | 3.82 | mm | 0.0764 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.68758 | mm | 0.0708 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.40114 | mm | 0.00884 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.0 deg, position 3 | 3.82 | mm | 0.0764 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
