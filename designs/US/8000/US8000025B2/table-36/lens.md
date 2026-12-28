# Zoom lens, 12 elements, 4.303 to 47.523 mm, f/3.26 to 5.09

- lens: US8000025B2/table-36
- source: US8000025B2
- example: Table 36, TABLE-US-00036 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.303 to 47.523
- f_number: 3.26 to 5.09
- half_field_deg: 42.54 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.303 to 47.523 mm at f/3.26 to
5.09, with a half field of 42.54 to 4.25 degrees. The table gives 3 positions.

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
| 1 | 4.3029 | 3.26492 | 42.5386 | 0.305 | 15.6472 | 3.8128 | 3.912 | 0.882266 |
| 2 | 13.8431 | 4.27074 | 14.6075 | 8.7705 | 5.0952 | 3.803 | 8.5617 | 0.877912 |
| 3 | 47.5229 | 5.09421 | 4.2542 | 18.1561 | 1.24 | 12.8535 | 2.849 | 0.873684 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.002 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.091 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.091 | 2.847 | 1.497 / 81.6 | element 3 |
| 4 | 103.181 | 0.15 | air |  |
| 5 | 19.835 | 2.179 | 1.72916 / 54.7 | element 4 |
| 6 | 64.491 | d6 | air |  |
| 7 | 41.936 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.21 | 2.92 | air |  |
| 9 | -29.767 | 0.4 | 1.7859 / 43.9 | element 6 |
| 10 | 12.335 | 0.475 | air |  |
| 11 | 10.211 | 1.341 | 1.94595 / 18 | element 7 |
| 12 | 47.24 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.308 | 1.767 | 1.497 / 81.6 | element 8 |
| 15 | 8241.759 | 1.156 | air |  |
| 16 | 8.465 | 1.399 | 1.80359 / 40.8 | element 9, asphere |
| 17 | 49.22 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | 49.22 | 0.4 | 1.84666 / 23.8 | element 11 |
| 19 | 5.286 | d19 | air |  |
| 20 | 11.768 | 1.578 | 1.51788 / 70.1 | element 12, asphere |
| 21 | -1903.051 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | -0.0941 | -1.77662E-03 | -2.08421E-04 | 6.73317E-05 | -2.73729E-05 | 5.3886E-06 | -5.55659E-07 | 2.29993E-08 |
| 20 | 0 | -7.79344E-04 | 6.10144E-05 | -8.72399E-06 | 2.05822E-07 | 1.30044E-08 | -4.94628E-10 | 4.06152E-13 |
| 21 | 0 | -9.00147E-04 | 7.98337E-05 | -1.3433E-05 | 7.25279E-07 | -1.80856E-08 | 3.94194E-10 | -6.62551E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3029 | mm | 0.0172 | printed | TABLE-US-00036 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88244 | mm | 0.006 | printed | TABLE-US-00036 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5386 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00036 or the text next to it |
| f_2 | focal length | position 2 | 13.8431 | mm | 0.0554 | printed | TABLE-US-00036 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87826 | mm | 0.00692 | printed | TABLE-US-00036 or the text next to it |
| f_3 | focal length | position 3 | 47.5229 | mm | 0.19 | printed | TABLE-US-00036 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87453 | mm | 0.0238 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
