# Zoom lens, 11 elements, 4.587 to 52.489 mm, f/3.45 to 5.62

- lens: US8000025B2/table-29
- source: US8000025B2
- example: Table 29, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.587 to 52.489
- f_number: 3.45 to 5.62
- half_field_deg: 41.01 to 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 3 aspheric surfaces. The focal length is 4.587 to 52.489 mm at f/3.45 to
5.62, with a half field of 41.01 to 4.21 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5865 | 3.44725 | 41.0129 | 0.3 | 18.5253 | 5.3803 | 2.5281 | 0.916126 |
| 2 | 14.9965 | 4.69828 | 14.5052 | 9.8706 | 6.1613 | 3.7677 | 8.9874 | 0.881005 |
| 3 | 52.4889 | 5.6211 | 4.2129 | 21.5407 | 1 | 11.8523 | 5.5237 | 0.870698 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.7784 | 0.75 | 1.85139 / 23.6 | element 1 |
| 2 | 15.0508 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 15.0508 | 4.5517 | 1.58913 / 61.2 | element 3 |
| 4 | -2009.8687 | d4 | air | asphere |
| 5 | 52.2217 | 0.4 | 1.95534 / 29.4 | element 4 |
| 6 | 5.6814 | 3.0742 | air |  |
| 7 | -23.9114 | 0.4 | 1.72668 / 53.6 | element 5 |
| 8 | 14.2289 | 0.15 | air |  |
| 9 | 10.8902 | 1.6234 | 1.94595 / 18 | element 6 |
| 10 | 165.4849 | d10 | air |  |
| 11 | infinity | 0.3 | air | stop |
| 12 | 4.1871 | 2.6579 | 1.49171 / 69.9 | element 7 |
| 13 | -22.4653 | 0.2 | air |  |
| 14 | 6.6079 | 1.5442 | 1.71418 / 29.7 | element 8, asphere |
| 15 | -18.3456 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -18.3456 | 0.4 | 2.0008 / 24.4 | element 10 |
| 17 | 4.7298 | d17 | air |  |
| 18 | 9.7662 | 1.3618 | 1.5176 / 63.5 | element 11, asphere |
| 19 | 23.4533 | d19 | air |  |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 6.68914E-06 | -9.9341E-10 | -8.2988E-11 | 4.79336E-13 | 0 |
| 14 | -1.97925 | -1.09715E-03 | -1.81257E-04 | 5.09203E-07 | -1.71341E-06 | 0 |
| 18 | 0 | -3.54076E-04 | 7.33046E-05 | -1.0018E-05 | 6.97991E-07 | -1.86608E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5865 | mm | 0.0183 | printed | TABLE-US-00029 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91651 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.0129 deg, position 1 | 3.51 | mm | 0.0702 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 14.9965 | mm | 0.06 | printed | TABLE-US-00029 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88175 | mm | 0.0075 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 52.4889 | mm | 0.21 | printed | TABLE-US-00029 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87169 | mm | 0.0262 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
