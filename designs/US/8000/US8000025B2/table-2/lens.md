# Zoom lens, 12 elements, 4.303 to 47.479 mm, f/3.26 to 5.09

- lens: US8000025B2/table-2
- source: US8000025B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.303 to 47.479
- f_number: 3.26 to 5.09
- half_field_deg: 41.67 to 4.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.303 to 47.479 mm at f/3.26 to
5.09, with a half field of 41.67 to 4.26 degrees. The table gives 3 positions.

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
| 1 | 4.3028 | 3.25644 | 41.6709 | 0.3128 | 15.4915 | 3.6304 | 4.0336 | 0.88476 |
| 2 | 13.8628 | 4.28046 | 14.5348 | 8.5714 | 4.8361 | 3.281 | 8.9532 | 0.87795 |
| 3 | 47.4786 | 5.09375 | 4.2566 | 18.1623 | 1.24 | 12.838 | 2.8539 | 0.87433 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.953 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.074 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.074 | 2.847 | 1.497 / 81.6 | element 3 |
| 4 | 102.599 | 0.15 | air |  |
| 5 | 19.755 | 2.179 | 1.72916 / 54.7 | element 4 |
| 6 | 63.585 | d6 | air |  |
| 7 | 41.656 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.199 | 2.92 | air |  |
| 9 | -29.778 | 0.4 | 1.7859 / 43.9 | element 6 |
| 10 | 12.492 | 0.475 | air |  |
| 11 | 10.24 | 1.331 | 1.94595 / 18 | element 7 |
| 12 | 46.298 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.304 | 1.767 | 1.497 / 81.6 | element 8 |
| 15 | 8241.759 | 1.156 | air |  |
| 16 | 8.558 | 1.399 | 1.80359 / 40.8 | element 9, asphere |
| 17 | 46.554 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | 46.554 | 0.4 | 1.84666 / 23.8 | element 11 |
| 19 | 5.326 | d19 | air |  |
| 20 | 11.655 | 1.578 | 1.51788 / 70.1 | element 12, asphere |
| 21 | -1903.051 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | -0.0853 | -1.79943E-03 | -1.98982E-04 | 6.52382E-05 | -2.7213E-05 | 5.37007E-06 | -5.53606E-07 | 2.29509E-08 |
| 20 | 0 | -6.55021E-04 | 6.29639E-05 | -8.78772E-06 | 2.06133E-07 | 1.31011E-08 | -4.97108E-10 | -5.00067E-13 |
| 21 | 0 | -7.19117E-04 | 8.06908E-05 | -1.39557E-05 | 7.59747E-07 | -1.68506E-08 | 1.71944E-10 | -5.16658E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3028 | mm | 0.0172 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88493 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6709 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.8628 | mm | 0.0555 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8783 | mm | 0.00693 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 47.4786 | mm | 0.19 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87516 | mm | 0.0237 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
