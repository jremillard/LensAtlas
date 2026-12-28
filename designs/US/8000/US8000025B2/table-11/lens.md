# Zoom lens, 12 elements, 4.301 to 48.286 mm, f/3.29 to 5.08

- lens: US8000025B2/table-11
- source: US8000025B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.301 to 48.286
- f_number: 3.29 to 5.08
- half_field_deg: 42.36 to 4.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.301 to 48.286 mm at f/3.29 to
5.08, with a half field of 42.36 to 4.18 degrees. The table gives 3 positions.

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
| 1 | 4.3008 | 3.29451 | 42.3554 | 0.327 | 15.8063 | 3.7135 | 3.9055 | 0.88349 |
| 2 | 13.8502 | 4.30437 | 14.5254 | 9.1087 | 5.0015 | 3.6945 | 8.4808 | 0.875225 |
| 3 | 48.286 | 5.08373 | 4.1813 | 19.1281 | 1 | 12.5209 | 2.6755 | 0.87239 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.54 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.974 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.974 | 2.87 | 1.497 / 81.6 | element 3 |
| 4 | 119.506 | 0.15 | air |  |
| 5 | 20.808 | 2.172 | 1.72916 / 54.7 | element 4 |
| 6 | 68.562 | d6 | air |  |
| 7 | 41.491 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.164 | 2.916 | air |  |
| 9 | -28.125 | 0.4 | 1.7725 / 49.6 | element 6 |
| 10 | 11.426 | 0.286 | air |  |
| 11 | 9.478 | 1.611 | 1.92286 / 20.9 | element 7 |
| 12 | 67.308 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.357 | 1.715 | 1.497 / 81.6 | element 8 |
| 15 | 8241.759 | 1.156 | air |  |
| 16 | 7.967 | 1.399 | 1.80359 / 40.8 | element 9, asphere |
| 17 | 29.752 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | 29.752 | 0.4 | 1.84666 / 23.8 | element 11 |
| 19 | 5.064 | d19 | air |  |
| 20 | 11.619 | 1.578 | 1.51835 / 70.3 | element 12, asphere |
| 21 | -1903.051 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | 0.0139021 | -1.64228E-03 | -2.91551E-04 | 1.15748E-04 | -3.67628E-05 | 5.42614E-06 | -3.77856E-07 | 9.18243E-09 |
| 20 | 0 | -8.71053E-04 | 8.45133E-05 | -9.60026E-06 | 1.40515E-07 | 1.12552E-08 | -2.70338E-10 | 0 |
| 21 | 0 | -9.33492E-04 | 9.55308E-05 | -1.40865E-05 | 6.99833E-07 | -2.23769E-08 | 5.21314E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3008 | mm | 0.0172 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88366 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.3554 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 13.8502 | mm | 0.0554 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87555 | mm | 0.00693 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 48.286 | mm | 0.193 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87318 | mm | 0.0241 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
