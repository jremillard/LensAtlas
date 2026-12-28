# Zoom lens, 12 elements, 4.312 to 48.243 mm, f/3.31 to 5.09

- lens: US8000025B2/table-8
- source: US8000025B2
- example: Table 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.312 to 48.243
- f_number: 3.31 to 5.09
- half_field_deg: 42.31 to 4.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.312 to 48.243 mm at f/3.31 to
5.09, with a half field of 42.31 to 4.19 degrees. The table gives 3 positions.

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
| 1 | 4.3124 | 3.3096 | 42.315 | 0.2933 | 15.666 | 3.7319 | 3.9651 | 0.883091 |
| 2 | 13.8547 | 4.32516 | 14.5314 | 8.9188 | 4.8668 | 3.4974 | 8.7248 | 0.876014 |
| 3 | 48.243 | 5.09038 | 4.1859 | 18.9576 | 1 | 12.5238 | 2.7722 | 0.87579 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.98 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.75 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.75 | 2.87 | 1.497 / 81.6 | element 3 |
| 4 | 113.52 | 0.15 | air |  |
| 5 | 20.593 | 2.172 | 1.72916 / 54.7 | element 4 |
| 6 | 66.928 | d6 | air |  |
| 7 | 42.416 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.219 | 2.865 | air |  |
| 9 | -26.305 | 0.4 | 1.72916 / 54.7 | element 6 |
| 10 | 11.777 | 0.414 | air |  |
| 11 | 9.858 | 1.611 | 1.92286 / 20.9 | element 7 |
| 12 | 50.775 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.345 | 1.715 | 1.497 / 81.6 | element 8 |
| 15 | 8241.759 | 1.156 | air |  |
| 16 | 8.14 | 1.399 | 1.80359 / 40.8 | element 9, asphere |
| 17 | 28.067 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | 28.067 | 0.4 | 1.84666 / 23.8 | element 11 |
| 19 | 5.124 | d19 | air |  |
| 20 | 11.584 | 1.578 | 1.51835 / 70.3 | element 12, asphere |
| 21 | -1903.051 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | 0.219356 | -1.73329E-03 | -2.48089E-04 | 8.95636E-05 | -3.13611E-05 | 5.3225E-06 | -4.61271E-07 | 1.57929E-08 |
| 20 | 0 | -7.99466E-04 | 7.92292E-05 | -9.47263E-06 | 1.69393E-07 | 1.30494E-08 | -4.31627E-10 | 0 |
| 21 | 0 | -8.52004E-04 | 8.93019E-05 | -1.40262E-05 | 7.55766E-07 | -2.22435E-08 | 3.91141E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3124 | mm | 0.0172 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88326 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.315 deg, position 1 | 3.48 | mm | 0.0696 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 13.8547 | mm | 0.0554 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87634 | mm | 0.00693 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 48.243 | mm | 0.193 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87658 | mm | 0.0241 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
