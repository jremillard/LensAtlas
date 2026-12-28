# Zoom lens, 6 elements, 6.308 to 17.692 mm, f/3.08 to 5.81

- lens: US8203799B2/example-2
- source: US8203799B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.308 to 17.692
- f_number: 3.08 to 5.81
- half_field_deg: 34.1 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 6 elements and 7 aspheric surfaces.
The focal length is 6.308 to 17.692 mm at f/3.08 to 5.81, with a half field of 34.1 to 12 degrees.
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
| 1 | 6.30789 | 3.0783 | 34.1 | 8.52548 | 2.79523 | 2.19549 |
| 2 | 9.8714 | 4.0254 | 20.9 | 4.3941 | 6.09082 | 1.82835 |
| 3 | 17.69203 | 5.811 | 12 | 0.3 | 11.99939 | 2.22126 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.901 | 0.5858 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 20.3839 | 0.5138 | 1.63494 / 23.22 | element 2 |
| 3 | 60.0006 | 0.6455 | 1.53071 / 55.69 | element 3 |
| 4 | 7.152 | d4 | air | asphere |
| 5 | 4.146 | 1.2013 | 1.85135 / 40.1 | element 4, asphere |
| 6 | -50.4776 | 0.1014 | air | asphere |
| 7 | infinity | 0.2 | air | stop |
| 8 | 5.4649 | 1.202 | 2.10223 / 16.77 | element 5, asphere |
| 9 | 2.4934 | d9 | air | asphere |
| 10 | 5930.4474 | 2.1914 | 1.7432 / 49.34 | element 6 |
| 11 | -7.2699 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.54771 / 62.84 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.39923 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 27.3613 | -1.8855E-03 | 6.3461E-05 | -9.5403E-07 |
| 4 | -0.4683 | -2.5749E-03 | 1.0384E-04 | -2.0419E-06 |
| 5 | -2.0914 | 5.599E-03 | -9.2419E-05 | 1.9178E-04 |
| 6 | -1 | 6.3593E-03 | -4.5597E-04 | 3.7058E-04 |
| 8 | 0 | -2.3424E-03 | 0 | 0 |
| 9 | -0.9339 | -1.5504E-03 | 1.0578E-03 | -2.0001E-04 |
| 11 | -5.265 | -7.0517E-04 | 7.4408E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.30789 | mm | 0.0252 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.39923 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.1 deg, position 1 | 3.82 | mm | 0.0764 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.8714 | mm | 0.0395 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.40983 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.9 deg, position 2 | 3.82 | mm | 0.0764 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.69203 | mm | 0.0708 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39987 | mm | 0.00885 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.0 deg, position 3 | 3.82 | mm | 0.0764 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
