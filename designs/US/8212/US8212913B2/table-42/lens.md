# Zoom lens, 12 elements, 4.754 to 82.547 mm, f/2.92 to 4.56

- lens: US8212913B2/table-42
- source: US8212913B2
- example: Table 42, TABLE-US-00042 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.754 to 82.547
- f_number: 2.92 to 4.56
- half_field_deg: 38.57 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.754 to 82.547 mm at f/2.92 to
4.56, with a half field of 38.57 to 2.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7536 | 2.91683 | 38.5704 | 0.6 | 30.24 | 6.665 | 5.4567 | 0.880976 |
| 2 | 33.0039 | 3.4651 | 6.2589 | 25.4734 | 3.6628 | 5.1475 | 12.081 | 0.872199 |
| 3 | 82.5469 | 4.56445 | 2.4724 | 32.038 | 2.1 | 20.0598 | 3.5091 | 0.887866 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.01477 | 1.15 | 2.2 / 24 | element 1 |
| 2 | 33.82397 | 4.887 | 1.497 / 81.6 | element 2 |
| 3 | -974.8757 | 0.15 | air |  |
| 4 | 30.0911 | 3.633 | 1.7716 / 45.4 | element 3 |
| 5 | 87.92091 | d5 | air |  |
| 6 | 24.93959 | 0.7 | 2 / 40 | element 4 |
| 7 | 8.51943 | 4.254 | air |  |
| 8 | -18.76832 | 0.8 | 2 / 40 | element 5 |
| 9 | 19.54481 | 1.4498 | air |  |
| 10 | 24.04482 | 1.728 | 1.99537 / 20.7 | element 6, asphere |
| 11 | -51.31582 | 0.45 | 1.49804 / 69.2 | element 7 |
| 12 | -55.39576 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 8.62229 | 1.673 | 1.7263 / 53.7 | element 8 |
| 15 | 227.60274 | 1.5554 | air |  |
| 16 | 9.82918 | 2.0491 | 1.75148 / 48.6 | element 9, asphere |
| 17 | -9.91647 | 0.6588 | 1.82007 / 32.2 | element 10 |
| 18 | 5.88545 | d18 | air |  |
| 19 | 12.299 | 2.5 | 1.48872 / 70.2 | element 11, asphere |
| 20 | -14.71787 | 0.45 | 1.82329 / 24.4 | element 12 |
| 21 | -22.92614 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.88664E-06 | -5.20387E-07 | 6.59968E-09 | -4.96316E-11 |
| 16 | 0 | -2.33956E-04 | -2.65008E-06 | -2.02882E-07 | 3.84967E-09 |
| 19 | 0 | -5.78616E-05 | 2.04386E-06 | -3.51185E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7536 | mm | 0.019 | printed | TABLE-US-00042 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88083 | mm | 0.006 | printed | TABLE-US-00042 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5704 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00042 or the text next to it |
| f_2 | focal length | position 2 | 33.0039 | mm | 0.132 | printed | TABLE-US-00042 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87197 | mm | 0.0165 | printed | TABLE-US-00042 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.2589 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00042 or the text next to it |
| f_3 | focal length | position 3 | 82.5469 | mm | 0.33 | printed | TABLE-US-00042 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88744 | mm | 0.0413 | printed | TABLE-US-00042 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4724 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00042 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
