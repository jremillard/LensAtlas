# Zoom lens, 7 elements, 5.12 to 38.8 mm, f/3.6 to 5.77

- lens: US8625204B2/example-5
- source: US8625204B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 38.8
- f_number: 3.6 to 5.77
- half_field_deg: 33.07 to 5.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the zoom lens". It has 7 elements and 6 aspheric surfaces. The focal length is 5.12 to
38.8 mm at f/3.6 to 5.77, with a half field of 33.07 to 5.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.6 | 33.07 | 1.34 | 18.06 | 6.59 | 2.93 |
| 2 | 15.09 | 4.73 | 14.4 | 9.84 | 4.29 | 5.85 | 8.49 |
| 3 | 38.8 | 5.77 | 5.7 | 21.47 | 0.95 | 13.48 | 5.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.731 | 3.08 | 1.7725 / 49.6 | element 1 |
| 2 | -44.5 | 0.7 | 2.00069 / 25.5 | element 2 |
| 3 | -660.947 | d3 | air |  |
| 4 | -40.853 | 1.2 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.213 | 1.72 | air | asphere |
| 6 | 8.896 | 1.75 | 2.14352 / 17.8 | element 4 |
| 7 | 14.622 | d7 | air |  |
| 8 | infinity | 0 | air |  |
| 9 | 5.374 | 1.85 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -14.96 | 0.4 | air | asphere |
| 11 | infinity | 0.45 | air | stop |
| 12 | 6.054 | 0.85 | 2.10205 / 16.8 | element 6 |
| 13 | 3.81 | d13 | air |  |
| 14 | 15.137 | 1.37 | 1.6935 / 53.2 | element 7, asphere |
| 15 | -189.659 | d15 | air | asphere |
| 16 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 0 | 0 | -4.29818E-07 | -1.13517E-08 | 3.66708E-10 | 0 |
| 5 | -0.49276 | -2.16559E-04 | 3.53753E-05 | -8.30673E-05 | 1.44243E-05 | -1.80771E-07 | -2.63647E-08 | 7.54152E-10 |
| 9 | -0.794622 | 0 | -4.84231E-04 | 0 | -4.57848E-05 | 2.39707E-06 | -1.24997E-06 | 0 |
| 10 | 0 | 0 | -5.05197E-05 | 0 | -2.85175E-05 | -9.18773E-06 | 0 | 0 |
| 14 | -0.207258 | -4.3693E-04 | 1.70319E-04 | 0 | -1.94233E-06 | 6.77357E-08 | 0 | 0 |
| 15 | 0 | 0 | -1.04916E-06 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.07 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 15.09 | mm | 0.0604 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51 | mm | 0.00755 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.4 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 38.8 | mm | 0.155 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.51 | mm | 0.0194 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.7 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `ih_1` (calculated 2.94946): the printed height is that without distortion.
