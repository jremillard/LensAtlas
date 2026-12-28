# Zoom lens, 8 elements, 16.32 to 48.5 mm, f/3.6 to 5.74

- lens: US8836846B2/example-3
- source: US8836846B2
- example: Numerical Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.32 to 48.5
- f_number: 3.6 to 5.74
- half_field_deg: 42.95 to 15.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 8 elements
and 7 aspheric surfaces. The focal length is 16.32 to 48.5 mm at f/3.6 to 5.74, with a half field of
42.95 to 15.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 16.32 | 3.6 | 42.95 | 29.008 | 1.5 | 2.377 | 17.998522 |
| 2 | 26 | 4.5 | 28.73 | 14.867 | 2.5 | 3.25 | 22.693849 |
| 3 | 48.5 | 5.74 | 15.88 | 1.5 | 6.354 | 4.229 | 28.121659 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 251.548 | 1.5 | 1.83481 / 42.72 | element 1 |
| 2 | 13.133 | 4.144 | air | asphere |
| 3 | 19.074 | 2 | 2.00272 / 19.32 | element 2 |
| 4 | 28 | d4 | air |  |
| 5 | 12.892 | 3.179 | 1.59201 / 67.02 | element 3, asphere |
| 6 | -957.351 | 1.2 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 10.338 | 3.399 | 1.497 / 81.61 | element 4 |
| 9 | -21.217 | 0.7 | 1.83481 / 42.72 | element 5 |
| 10 | 9.596 | 1 | air |  |
| 11 | 11.35 | 2.893 | 1.59201 / 67.02 | element 6, asphere |
| 12 | -29.241 | d12 | air | asphere |
| 13 | 94.059 | 0.8 | 1.8208 / 42.71 | element 7, asphere |
| 14 | 11.307 | d14 | air | asphere |
| 15 | 21.122 | 2 | 1.84666 / 23.78 | element 8 |
| 16 | 39.798 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.899255 | 3.58297E-05 | 6.95706E-08 | 3.52391E-10 | -1.22421E-12 |
| 5 | 0 | 3.61878E-06 | 4.42306E-07 | -5.04665E-09 | 1.62543E-10 |
| 6 | 0 | 3.39302E-06 | 4.85352E-07 | -1.08617E-10 | 4.91059E-11 |
| 11 | 0 | -5.43534E-05 | 6.27748E-06 | -1.0702E-07 | 6.45676E-09 |
| 12 | 0 | 8.08175E-05 | 9.53634E-06 | -2.56744E-07 | 1.16497E-08 |
| 13 | 0 | -3.56752E-04 | 1.64689E-05 | -4.12927E-07 | 3.28491E-09 |
| 14 | 0 | -3.52095E-04 | 1.47477E-05 | -3.85762E-07 | 3.09277E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.32 | mm | 0.0653 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
