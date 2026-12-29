# Zoom lens, 12 elements, 18.54 to 53.4 mm, f/3.62 to 5.78

- lens: US7599123B2/example-3
- source: US7599123B2
- example: Example 3, TABLE-US-00003 in text.md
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
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.62 | 39.1 | 34.178 | 2.47 | 12.113 | 37.721511 |
| 2 | 35.11 | 3.62 | 22.2 | 12.471 | 7.827 | 6.756 | 50.836357 |
| 3 | 53.4 | 5.78 | 14.85 | 5.531 | 12.067 | 2.517 | 65.212738 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.437 | 1.5 | 1.5168 / 64.12 | element 1 |
| 2 | 17.205 | 0.1 | 1.55389 / 38.09 | element 2 |
| 3 | 15.012 | 10.8 | air | asphere |
| 4 | -60.085 | 1 | 1.5168 / 64.12 | element 3 |
| 5 | 30.716 | 3 | 1.71736 / 29.52 | element 4 |
| 6 | 152.832 | d6 | air |  |
| 7 | 46.938 | 2.5 | 1.5168 / 64.12 | element 5 |
| 8 | -50.104 | 0.2 | air |  |
| 9 | 23.342 | 3.6 | 1.5168 / 64.12 | element 6 |
| 10 | -36.867 | 1.5 | 1.7552 / 27.51 | element 7 |
| 11 | 1555.847 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | -47.357 | 2 | 1.7495 / 35.04 | element 8 |
| 14 | -11.884 | 1 | 1.71999 / 50.24 | element 9 |
| 15 | 37.372 | d15 | air |  |
| 16 | -243.758 | 2.7 | 1.5168 / 64.12 | element 10 |
| 17 | -23.094 | 0.1 | air |  |
| 18 | 65.009 | 4.8 | 1.5168 / 64.12 | element 11 |
| 19 | -15.997 | 1 | 1.7495 / 35.04 | element 12 |
| 20 | -52.132 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.7921E-05 | 2.5696E-08 | -1.1686E-12 | 1.8642E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.628 | mm | 0.151 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 35.11 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.745 | mm | 0.203 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.109 | mm | 0.26 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Field: the plots of the patent are labelled up to these angles.
