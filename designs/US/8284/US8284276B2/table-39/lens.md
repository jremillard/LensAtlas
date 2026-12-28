# Zoom lens, 12 elements, 4.3 to 47.458 mm, f/3.26 to 5.06

- lens: US8284276B2/table-39
- source: US8284276B2
- example: Table 39, TABLE-US-00039 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 47.458
- f_number: 3.26 to 5.06
- half_field_deg: 42.86 to 4.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.3 to 47.458 mm at f/3.26 to 5.06,
with a half field of 42.86 to 4.26 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.2998 | 3.26307 | 42.8635 | 0.305 | 15.2547 | 3.9267 | 3.8829 | 0.873642 |
| 2 | 13.8577 | 4.22605 | 14.518 | 9.0407 | 5.0015 | 3.703 | 8.5661 | 0.868065 |
| 3 | 47.4583 | 5.06442 | 4.2583 | 18.2431 | 1.24 | 12.8393 | 2.8474 | 0.866849 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.296 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.189 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.189 | 2.857 | 1.497 / 81.6 | element 3 |
| 4 | 108.033 | 0.15 | air |  |
| 5 | 20.453 | 2.176 | 1.72916 / 54.7 | element 4 |
| 6 | 72.919 | d6 | air |  |
| 7 | 51.45 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.225 | 2.88 | air |  |
| 9 | -33.139 | 0.4 | 1.7859 / 43.9 | element 6 |
| 10 | 11.811 | 0.467 | air |  |
| 11 | 9.759 | 1.389 | 1.94595 / 18 | element 7 |
| 12 | 40.8 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.917 | 1.834 | 1.60602 / 57.4 | element 8, asphere |
| 15 | -12.3 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -12.3 | 0.744 | 1.84666 / 23.8 | element 10 |
| 17 | -20.458 | 1.34 | air |  |
| 18 | 10.299 | 0.803 | 1.9954 / 20.7 | element 11, asphere |
| 19 | 5.316 | d19 | air |  |
| 20 | 11.888 | 1.577 | 1.51835 / 70.3 | element 12, asphere |
| 21 | -586.414 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -4.87214E-04 | -3.67232E-05 | 1.22587E-05 | -2.94245E-06 | 3.29255E-07 | -9.71641E-09 | -7.68082E-10 |
| 18 | 0 | -1.16235E-03 | -7.02341E-05 | 8.26548E-07 | -1.03094E-06 | 2.73287E-07 | -5.65024E-08 | 5.26646E-09 |
| 20 | 0 | -5.35774E-04 | 3.02823E-05 | -9.38385E-06 | 5.44017E-07 | 4.39358E-09 | -1.4136E-09 | 2.98041E-11 |
| 21 | 0 | -6.64748E-04 | 3.66417E-05 | -1.31889E-05 | 1.02733E-06 | -2.21503E-08 | -8.57851E-10 | 3.13948E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2998 | mm | 0.0172 | printed | TABLE-US-00039 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87367 | mm | 0.006 | printed | TABLE-US-00039 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.8635 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00039 or the text next to it |
| f_2 | focal length | position 2 | 13.8577 | mm | 0.0554 | printed | TABLE-US-00039 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.86814 | mm | 0.00693 | printed | TABLE-US-00039 or the text next to it |
| f_3 | focal length | position 3 | 47.4583 | mm | 0.19 | printed | TABLE-US-00039 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.86731 | mm | 0.0237 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
