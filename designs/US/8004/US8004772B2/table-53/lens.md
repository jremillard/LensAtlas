# Zoom lens, 6 elements, 4.986 to 23.141 mm, f/2.96 to 6.08

- lens: US8004772B2/table-53
- source: US8004772B2
- example: Table 53, TABLE-US-00053 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.986 to 23.141
- f_number: 2.96 to 6.08
- half_field_deg: 39.91 to 9.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 4.986 to 23.141 mm at f/2.96 to 6.08,
with a half field of 39.91 to 9.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.9861 | 2.9552 | 39.9116 | 14.2276 | 2.636 | 4.4231 | 0.410675 |
| 2 | 11.0001 | 4.87262 | 19.5373 | 5.5541 | 11.7632 | 2.0461 | 0.342695 |
| 3 | 23.1414 | 6.08135 | 9.4812 | 0.2 | 23.2131 | 2.6861 | 0.37638 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.70102 | 1.06 | 1.8528 / 39 | element 1 |
| 2 | 5.57066 | 1.504 | air | asphere |
| 3 | 8.68434 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 4.39069 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 6 | -70.26053 | 0.4 | 1.80518 / 25.5 | element 4 |
| 7 | 3.79211 | 0.4769 | air |  |
| 8 | 14.95528 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 9 | -16.77307 | 0.3 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 75.54035 | 1.334 | 1.68863 / 52.8 | element 6, asphere |
| 12 | -16.87201 | d12 | air | asphere |
| 13 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.10895 | 9.8011E-04 | 5.37935E-06 | -3.31816E-06 | 2.8255E-07 | -9.79287E-09 | 1.19194E-10 |
| 3 | 0 | 3.1662E-04 | 4.52889E-06 | -2.24766E-06 | 1.71664E-07 | -5.47562E-09 | 6.19684E-11 |
| 5 | -0.223619 | -3.15552E-04 | 4.51483E-06 | -3.56603E-06 | 2.70787E-07 | 0 | 0 |
| 11 | 0 | -5.09159E-04 | 3.02877E-06 | -1.27336E-06 | 1.46792E-07 | -1.63257E-09 | 0 |
| 12 | 0 | -5.90562E-04 | -3.70497E-06 | 3.88633E-07 | 2.62396E-08 | 1.43856E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.9861 | mm | 0.0199 | printed | TABLE-US-00053 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.41065 | mm | 0.006 | printed | TABLE-US-00053 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.9116 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00053 or the text next to it |
| f_2 | focal length | position 2 | 11.0001 | mm | 0.044 | printed | TABLE-US-00053 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.34276 | mm | 0.006 | printed | TABLE-US-00053 or the text next to it |
| f_3 | focal length | position 3 | 23.1414 | mm | 0.0926 | printed | TABLE-US-00053 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37653 | mm | 0.0116 | printed | TABLE-US-00053 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
