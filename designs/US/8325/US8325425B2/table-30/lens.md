# Zoom lens, 8 elements, 6.798 to 44.471 mm, f/3.36 to 4.54

- lens: US8325425B2/table-30
- source: US8325425B2
- example: Table 30, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.798 to 44.471
- f_number: 3.36 to 4.54
- half_field_deg: 32.05 to 4.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 6.798 to 44.471 mm at f/3.36 to 4.54,
with a half field of 32.05 to 4.9 degrees. The table gives 3 positions.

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
| 1 | 6.7983 | 3.35579 | 32.0536 | 0.6 | 15.2623 | 2.5571 | 7.2306 | 0.500773 |
| 2 | 17.3298 | 3.99862 | 12.6171 | 11.6273 | 4.7479 | 3.4896 | 9.7337 | 0.529041 |
| 3 | 44.4713 | 4.53813 | 4.8991 | 24.8265 | 1.45 | 12.7618 | 2.5063 | 0.506608 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.92026 | 0.8 | 2.0017 / 20.6 | element 1 |
| 2 | 17.2385 | 2.5 | 1.8042 / 46.5 | element 2 |
| 3 | 91.93466 | d3 | air | asphere |
| 4 | -86.26322 | 1 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.30963 | 1.0957 | air | asphere |
| 6 | 7.43523 | 1.7 | 2.0017 / 20.6 | element 4 |
| 7 | 14.3527 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.78659 | 2.1 | 1.77377 / 47.2 | element 5, asphere |
| 10 | 10.28002 | 0.8 | 1.92286 / 20.9 | element 6 |
| 11 | 4.30394 | 0.5 | air |  |
| 12 | 11.80608 | 1.5 | 1.8042 / 46.5 | element 7 |
| 13 | -41.97623 | d13 | air |  |
| 14 | 18.2336 | 1.8 | 1.8042 / 46.5 | element 8, asphere |
| 15 | 449.2061 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.16573E-06 | 3.73564E-10 | 0 | 0 |
| 4 | 0 | 4.11218E-05 | 4.14113E-07 | 0 | 0 |
| 5 | -2.55557 | 1.78988E-03 | -2.05242E-05 | 4.89013E-07 | 9.76558E-10 |
| 9 | -0.457612 | 8.64666E-05 | 3.31418E-05 | -6.94709E-06 | 6.20715E-07 |
| 14 | 0 | 3.07143E-05 | 2.65662E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7983 | mm | 0.0272 | printed | TABLE-US-00030 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50091 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.0536 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 17.3298 | mm | 0.0693 | printed | TABLE-US-00030 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52914 | mm | 0.00866 | printed | TABLE-US-00030 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.6171 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 44.4713 | mm | 0.178 | printed | TABLE-US-00030 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50678 | mm | 0.0222 | printed | TABLE-US-00030 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.8991 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
