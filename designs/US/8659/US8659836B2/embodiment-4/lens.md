# Zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.83

- lens: US8659836B2/embodiment-4
- source: US8659836B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.531
- f_number: 3.64 to 5.83
- half_field_deg: 40.62 to 14.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 10 aspheric surfaces. The focal length is 14.49
to 40.531 mm at f/3.64 to 5.83, with a half field of 40.62 to 14.79 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4902 | 3.64068 | 40.616 | 15.8208 | 1.6009 | 6.286 | 14.198999 |
| 2 | 24.2344 | 5.30433 | 24.4734 | 6.4045 | 5.8264 | 7.759 | 14.198763 |
| 3 | 40.5309 | 5.8251 | 14.7892 | 0.6 | 12.7994 | 9.2102 | 14.197883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.8122 | 0.8 | 1.88202 / 37.2 | element 1, asphere |
| 2 | 10.3174 | 5.4366 | air | asphere |
| 3 | -14.5742 | 0.5 | 1.59282 / 68.6 | element 2 |
| 4 | -1000 | 0.2 | air |  |
| 5 | 19.1724 | 1.0647 | 2.10205 / 16.8 | element 3, asphere |
| 6 | 28.585 | d6 | air | asphere |
| 7 | 12.2782 | 2.0178 | 1.772 / 50 | element 4, asphere |
| 8 | -182.3351 | 1 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 22.896 | 0.4 | 1.90366 / 31.3 | element 5 |
| 11 | 7.4339 | 3.572 | 1.497 / 81.6 | element 6 |
| 12 | -21.8743 | 1.5107 | air |  |
| 13 | 37.785 | 1.2 | 1.56732 / 42.8 | element 7 |
| 14 | 1586.5421 | d14 | air |  |
| 15 | -1000 | 0.4 | 1.772 / 50 | element 8, asphere |
| 16 | 11.48 | d16 | air | asphere |
| 17 | 48.7245 | 3.2603 | 1.772 / 50 | element 9, asphere |
| 18 | -47.9306 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 4.16056E-06 | -5.19146E-08 | 2.99935E-10 |
| 2 | 0 | -4.50536E-05 | 5.14644E-06 | -2.73697E-08 | 2.08043E-10 |
| 5 | 0 | -1E-04 | -1.87047E-06 | 7.02474E-08 | -1.76181E-09 |
| 6 | 0 | -7.06022E-05 | -1.97528E-06 | 5.82696E-08 | -1.4958E-09 |
| 7 | 0 | -3.76443E-05 | 1.12426E-06 | -6.60393E-08 | 1.08363E-09 |
| 8 | 0 | 6.26144E-05 | 8.45642E-07 | -6.35933E-08 | 1.10605E-09 |
| 15 | 0 | 0 | 9.63824E-06 | -8.65166E-07 | 2.00803E-08 |
| 16 | 0 | 1.35913E-05 | 9.74296E-06 | -9.11387E-07 | 2.01414E-08 |
| 17 | 0 | 4.52883E-07 | 5.0064E-07 | -2.2373E-09 | -3.3721E-11 |
| 18 | 0 | -2.00066E-05 | 1.79875E-07 | 3.90277E-09 | -6.4218E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4902 | mm | 0.058 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.616 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 24.2344 | mm | 0.0969 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 40.5309 | mm | 0.162 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
