# Zoom lens, 12 elements, 18.54 to 53.4 mm, f/3.62 to 5.78

- lens: US7599123B2/table-1
- source: US7599123B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 53.4
- f_number: 3.62 to 5.78
- half_field_deg: 39.1 to 14.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 12 elements and one aspheric surface. The focal length is 18.54 to
53.4 mm at f/3.62 to 5.78, with a half field of 39.1 to 14.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.62 | 39.1 | 29.917 | 3.487 | 12.74 | 38.943929 |
| 2 | 34.97 | 3.62 | 22.24 | 9.045 | 9.501 | 6.725 | 51.586479 |
| 3 | 53.4 | 5.78 | 14.85 | 2.222 | 14.075 | 2.151 | 66.280478 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.114 | 2 | 1.5168 / 64.12 | element 1 |
| 2 | 16.936 | 0.1 | 1.55389 / 38.09 | element 2 |
| 3 | 15.331 | 10.8 | air | asphere |
| 4 | -83.532 | 1 | 1.51823 / 58.89 | element 3 |
| 5 | 32.979 | 1.2 | air |  |
| 6 | 31.8 | 2.9 | 1.71736 / 29.52 | element 4 |
| 7 | 97.637 | d7 | air |  |
| 8 | 41.033 | 1 | 1.75692 / 31.59 | element 5 |
| 9 | 18.279 | 3.7 | 1.5186 / 69.89 | element 6 |
| 10 | -38.345 | 0.1 | air |  |
| 11 | 19.951 | 2.5 | 1.5168 / 64.12 | element 7 |
| 12 | 60.585 | d12 | air |  |
| 13 | infinity | 1.8 | air | stop |
| 14 | -37.083 | 2.2 | 1.78472 / 25.68 | element 8 |
| 15 | -13.729 | 1 | 1.71999 / 50.24 | element 9 |
| 16 | 48.172 | d16 | air |  |
| 17 | -131.46 | 2.9 | 1.5186 / 69.89 | element 10 |
| 18 | -20.664 | 0.5 | air |  |
| 19 | 78.812 | 4.9 | 1.51823 / 58.89 | element 11 |
| 20 | -15.343 | 1 | 1.7552 / 27.51 | element 12 |
| 21 | -49.628 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.4877E-05 | 1.9704E-08 | 4.9476E-12 | 9.9439E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.969 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 34.97 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.611 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.31 | mm | 0.265 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Field: the plots of the patent are labelled up to these angles.
