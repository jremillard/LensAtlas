# Zoom lens, 7 elements, 3.202 to 9.602 mm, f/2.8 to 5.57

- lens: US8203799B2/example-5
- source: US8203799B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.202 to 9.602
- f_number: 2.8 to 5.57
- half_field_deg: 38.6 to 12.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 7 elements and 7 aspheric surfaces.
The focal length is 3.202 to 9.602 mm at f/2.8 to 5.57, with a half field of 38.6 to 12.9 degrees.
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
| 1 | 3.2024 | 2.8 | 38.6 | 5.7586 | 0.70762 | 1.81426 |
| 2 | 5.52859 | 3.7887 | 21.7 | 2.49827 | 3.32057 | 1.47518 |
| 3 | 9.60234 | 5.5747 | 12.9 | 0.66791 | 6.80144 | 0.81259 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.0151 | 0.4 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 3.9483 | 0.5 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 5.6397 | d3 | air | asphere |
| 4 | infinity | -0.2 | air | stop |
| 5 | 1.9153 | 1 | 1.53071 / 55.69 | element 3, asphere |
| 6 | 10.0969 | 0.1 | 1.63387 / 23.38 | element 4 |
| 7 | 2.9847 | 0.5 | 1.53071 / 55.69 | element 5, asphere |
| 8 | 6.2567 | d8 | air | asphere |
| 9 | -21.0886 | 1.1 | 1.53071 / 55.69 | element 6 |
| 10 | -2.5941 | d10 | air | asphere |
| 11 | -2.8381 | 0.4 | 1.53071 / 55.69 | element 7, conic |
| 12 | 1205.8829 | 0.2 | air |  |
| 13 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.31809 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.8846E-03 | 2.2647E-04 | 2.3414E-06 | -3.9356E-07 |
| 2 | 0 | -4.8072E-03 | 3.0333E-04 | 0 | 0 |
| 3 | 0 | -6.5726E-03 | 5.1667E-04 | 5.6274E-06 | 0 |
| 5 | -1.603 | 3.0923E-02 | 1.6127E-03 | 0 | 0 |
| 7 | -0.406 | -5.61E-02 | 1.5153E-01 | -1.1741E-01 | 0 |
| 8 | 0.485 | 5.732E-02 | -2.8906E-02 | 3.1993E-02 | 0 |
| 10 | -4.1496 | -1.604E-02 | 2.057E-03 | -1.3561E-04 | 0 |
| 11 | -1.4067 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.2024 | mm | 0.0128 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.31809 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.6 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 5.52859 | mm | 0.0221 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.31802 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.7 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 9.60234 | mm | 0.0384 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.3182 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.9 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
