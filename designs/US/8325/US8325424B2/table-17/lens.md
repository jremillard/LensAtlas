# Zoom lens, 8 elements, 5.147 to 29.09 mm, f/3.28 to 5.61

- lens: US8325424B2/table-17
- source: US8325424B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.147 to 29.09
- f_number: 3.28 to 5.61
- half_field_deg: 39.64 to 7.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.147 to 29.09 mm at f/3.28 to 5.61,
with a half field of 39.64 to 7.58 degrees. The table gives 3 positions.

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
| 1 | 5.1467 | 3.2798 | 39.6446 | 0.5 | 13.7902 | 2.0482 | 5.6833 | 0.516459 |
| 2 | 12.2494 | 4.14117 | 17.0676 | 6.789 | 4.9612 | 6.1467 | 6.268 | 0.485542 |
| 3 | 29.0902 | 5.61334 | 7.5838 | 14.0599 | 1.45 | 13.9872 | 2.5617 | 0.486676 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.91925 | 0.7 | 2.0017 / 20.6 | element 1 |
| 2 | 19.98281 | 2.8 | 1.76802 / 49.2 | element 2 |
| 3 | -103.2502 | d3 | air | asphere |
| 4 | -22.49507 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.57366 | 0.9055 | air | asphere |
| 6 | 7.37692 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 16.02009 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.61199 | 2 | 1.85976 / 40.6 | element 5, asphere |
| 10 | -24.8835 | 0.75 | 1.84666 / 23.8 | element 6 |
| 11 | 4.014 | 0.65 | air |  |
| 12 | 37.05789 | 1.7 | 1.883 / 40.8 | element 7 |
| 13 | -13.32109 | d13 | air |  |
| 14 | -53.65745 | 1.75 | 1.72916 / 54.7 | element 8, asphere |
| 15 | -10.88388 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.49664E-06 | 8.32166E-08 | -1.86812E-09 | 1.35563E-11 |
| 4 | 0 | 3.21225E-04 | -3.69715E-06 | 1.31982E-08 | 7.4933E-11 |
| 5 | -3.85293 | 2.46791E-03 | -5.22942E-05 | 1.46924E-06 | -2.07319E-08 |
| 9 | -0.341482 | -2.06492E-04 | -4.06797E-06 | 1.45582E-06 | 2.49143E-07 |
| 14 | 0 | -1.53654E-04 | 2.28406E-05 | -1.1975E-06 | 2.33325E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1467 | mm | 0.0206 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51662 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6446 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 12.2494 | mm | 0.049 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48573 | mm | 0.00612 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.0676 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 29.0902 | mm | 0.116 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4873 | mm | 0.0145 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.5838 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
