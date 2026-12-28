# Zoom lens, 8 elements, 5.146 to 29.106 mm, f/3.3 to 5.64

- lens: US8325424B2/table-20
- source: US8325424B2
- example: Table 20, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.146 to 29.106
- f_number: 3.3 to 5.64
- half_field_deg: 39.65 to 7.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.146 to 29.106 mm at f/3.3 to 5.64,
with a half field of 39.65 to 7.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1459 | 3.30007 | 39.6542 | 0.5 | 13.6634 | 2.0228 | 5.806 | 0.514267 |
| 2 | 12.2513 | 4.13787 | 17.0649 | 6.8693 | 4.901 | 5.904 | 6.4698 | 0.489607 |
| 3 | 29.1062 | 5.6373 | 7.5694 | 13.9472 | 1.45 | 14.0872 | 2.5563 | 0.492005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.71329 | 0.7 | 2.0017 / 20.6 | element 1 |
| 2 | 19.42508 | 2.8 | 1.76802 / 49.2 | element 2 |
| 3 | -115.2036 | d3 | air | asphere |
| 4 | -21.87243 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.39818 | 0.9244 | air | asphere |
| 6 | 7.35762 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 16.90012 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.5509 | 2 | 1.85976 / 40.6 | element 5, asphere |
| 10 | 32.15726 | 0.75 | 1.92286 / 20.9 | element 6 |
| 11 | 4.10556 | 0.65 | air |  |
| 12 | 28.55014 | 1.7 | 1.883 / 40.8 | element 7 |
| 13 | -13.03525 | d13 | air |  |
| 14 | -56.93994 | 1.75 | 1.77377 / 47.2 | element 8, asphere |
| 15 | -11.83795 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.25518E-06 | 8.05537E-08 | -1.83404E-09 | 1.3619E-11 |
| 4 | 0 | 3.7637E-04 | -5.5449E-06 | 4.02068E-08 | -8.60389E-11 |
| 5 | -3.69163 | 2.59884E-03 | -5.44387E-05 | 1.45475E-06 | -2.17379E-08 |
| 9 | -0.414883 | -9.21666E-05 | -2.91362E-07 | 1.6043E-06 | 2.49143E-07 |
| 14 | 0 | -1.24204E-04 | 2.14219E-05 | -1.13415E-06 | 2.25228E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1459 | mm | 0.0206 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51436 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6542 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 12.2513 | mm | 0.049 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48968 | mm | 0.00613 | printed | TABLE-US-00020 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.0649 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 29.1062 | mm | 0.116 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49235 | mm | 0.0146 | printed | TABLE-US-00020 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.5694 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
