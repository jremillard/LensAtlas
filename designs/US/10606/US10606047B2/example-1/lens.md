# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.84 to 2.9

- lens: US10606047B2/example-1
- source: US10606047B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.84 to 2.9
- half_field_deg: 53.9 to 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.84 to 2.9, with a half field of
53.9 to 30.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.84 | 53.9 | 25.6 | 3 | 12 | 27.56 |
| 2 | 23.5 | 2.89 | 40.5 | 11.753 | 11.057 | 6.595 | 34.986 |
| 3 | 34 | 2.9 | 30.1 | 2 | 14.758 | 1.2 | 50.202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.63094 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 12.038 | air | asphere |
| 3 | -163.31283 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 106.92575 | 2.42 | air |  |
| 5 | -163.11816 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 54.83939 | 1.2 | air |  |
| 7 | 48.77184 | 5.134 | 1.7552 / 27.6 | element 4 |
| 8 | -212.53934 | d8 | air |  |
| 9 | 45.70675 | 3.974 | 1.64769 / 33.7 | element 5 |
| 10 | -288.07145 | 0.1 | air |  |
| 11 | 48.60693 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 19.56306 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 60.48377 | 5.686 | air |  |
| 14 | 50.4832 | 5.971 | 1.497 / 81.7 | element 8 |
| 15 | -36.76255 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -56.36078 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -44.67424 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | 136.86704 | 0.1 | air |  |
| 20 | 78.75412 | 3.763 | 1.84666 / 23.8 | element 11 |
| 21 | -61.79495 | 2 | air |  |
| 22 | -66.55193 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 33.85946 | 3.577 | 1.80518 / 25.4 | element 13 |
| 24 | 166.11512 | d24 | air | asphere |
| 25 | 32.35576 | 7.398 | 1.497 / 81.7 | element 14 |
| 26 | -47.64507 | 0.1 | air |  |
| 27 | 44.76173 | 8.068 | 1.497 / 81.7 | element 15 |
| 28 | -28 | 1.5 | 1.7495 / 35.2 | element 16 |
| 29 | 112.8798 | 0.5 | air |  |
| 30 | 62.06564 | 6.433 | 1.497 / 81.7 | element 17 |
| 31 | -60 | 2 | 1.8061 / 41 | element 18 |
| 32 | 1756.27 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.39893E-06 | -3.02265E-09 | -3.9849E-12 | 7.49728E-15 |
| 2 | -1 | 1.03248E-05 | -2.60887E-09 | 1.01418E-10 | -3.52377E-13 |
| 3 | 0 | -2.78891E-06 | 8.09697E-10 | 3.72105E-11 | -1.98773E-13 |
| 24 | 0 | -1.69763E-06 | -2.10001E-10 | 9.14225E-12 | -1.74272E-14 |
| 32 | 0 | 1.63396E-05 | 8.5571E-09 | 1.48907E-11 | 9.87697E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.56 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.9 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.986 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.202 | mm | 0.201 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
