# Zoom lens, 9 elements, 6.22 to 18.595 mm, f/3.12 to 5.9

- lens: US8203799B2/example-16
- source: US8203799B2
- example: Example 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.22 to 18.595
- f_number: 3.12 to 5.9
- half_field_deg: 35 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 9 elements and 6 aspheric surfaces.
The focal length is 6.22 to 18.595 mm at f/3.12 to 5.9, with a half field of 35 to 11.3 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.21961 | 3.116 | 35 | 11.4437 | 4.52788 | 2.18372 |
| 2 | 10.7392 | 4.3832 | 19.6 | 5.81199 | 5.67324 | 6.6656 |
| 3 | 18.59456 | 5.9 | 11.3 | 0.3 | 15.58729 | 2.27378 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.8026 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 9.2873 | 1.8 | air |  |
| 3 | infinity | 7 | 1.90366 / 31.31 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 27.6354 | 0.7 | 1.53071 / 55.69 | element 2, asphere |
| 6 | 24.5525 | 0.35 | 1.7629 / 15.8 | element 3, asphere |
| 7 | 178.1062 | 0.6 | 1.53071 / 55.69 | element 4 |
| 8 | 13.8043 | d8 | air | asphere |
| 9 | 7.307 | 1.8 | 1.8061 / 40.92 | element 5, asphere |
| 10 | -22.2795 | 0.1 | air | asphere |
| 11 | infinity | 0.2 | air | stop |
| 12 | 6.8649 | 1.2 | 1.741 / 52.64 | element 6 |
| 13 | -73.943 | 0.4 | 1.84666 / 23.78 | element 7 |
| 14 | 4.1446 | d14 | air |  |
| 15 | -311.5513 | 0.6 | 1.58313 / 59.38 | element 8 |
| 16 | 12.1293 | d16 | air |  |
| 17 | 11.3795 | 2 | 1.8061 / 40.92 | element 9, asphere |
| 18 | -29.3636 | 2.9706 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.38967 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -9.4957E-04 | 5.9841E-06 | 4.4992E-07 |
| 6 | 0 | -1.2452E-04 | 0 | 0 |
| 8 | -1.2598 | -1.1437E-03 | 1.8648E-05 | 4.954E-07 |
| 9 | -1.8866 | 2.3465E-04 | 3.5155E-06 | 1.0995E-07 |
| 10 | -1 | 1.757E-04 | -2.5719E-06 | 3.2121E-07 |
| 17 | 0 | -9.1445E-05 | -1.4656E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.21961 | mm | 0.0249 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.38967 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.0 deg, position 1 | 3.82 | mm | 0.0764 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 10.7392 | mm | 0.043 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.39236 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.6 deg, position 2 | 3.82 | mm | 0.0764 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 18.59456 | mm | 0.0744 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.38762 | mm | 0.0093 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.3 deg, position 3 | 3.82 | mm | 0.0764 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
