# Zoom lens, 18 elements, 12.421 to 96.49 mm, f/4.15 to 5.8

- lens: US8842209B2/embodiment-4
- source: US8842209B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.421 to 96.49
- f_number: 4.15 to 5.8
- half_field_deg: 42.05 to 6.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 18 elements and 5 aspheric surfaces. The focal length is 12.421
to 96.49 mm at f/4.15 to 5.8, with a half field of 42.05 to 6.26 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d24 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.421 | 4.15057 | 42.0524 | 0.7 | 28.4054 | 10.193 | 1.9403 | 4.3496 | 14.745744 |
| 2 | 34.6215 | 5.00052 | 17.0842 | 14.228 | 14.8773 | 1.5507 | 2.6264 | 12.3059 | 14.795942 |
| 3 | 96.4904 | 5.80109 | 6.2646 | 28.1038 | 1 | 0.7 | 3.5228 | 12.2617 | 14.6734 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.4338 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 43.4112 | 7.766 | 1.497 / 81.6 | element 2 |
| 3 | -257.8962 | 0.2 | air |  |
| 4 | 35.7377 | 4.0866 | 1.79646 / 46.8 | element 3 |
| 5 | 105.9926 | d5 | air |  |
| 6 | -1972.3468 | 0.1 | 1.51358 / 51.6 | element 4, asphere |
| 7 | 295.6791 | 1 | 1.91082 / 35.2 | element 5 |
| 8 | 11.8054 | 6.6499 | air |  |
| 9 | -21.4525 | 0.6 | 1.91082 / 35.2 | element 6 |
| 10 | 190.3379 | 0.2 | air |  |
| 11 | 50.8039 | 5.4384 | 1.94595 / 18 | element 7 |
| 12 | -43.5456 | 0.55 | 1.91082 / 35.2 | element 8 |
| 13 | -46.0892 | d13 | air |  |
| 14 | infinity | 1.8209 | air | stop |
| 15 | 25.4983 | 0.784 | 1.92286 / 20.9 | element 9 |
| 16 | 27.9069 | d16 | air |  |
| 17 | 11.1898 | 3.5833 | 1.51329 / 56.7 | element 10 |
| 18 | -592.2295 | 0.2 | air |  |
| 19 | 15.2621 | 2.3783 | 1.58313 / 59.5 | element 11, asphere |
| 20 | -130.0803 | 0.55 | 1.91082 / 35.2 | element 12 |
| 21 | 11.1385 | 1.3 | air |  |
| 22 | 16.9891 | 4.4334 | 1.58913 / 61.3 | element 13, asphere |
| 23 | -11.4847 | 0.5 | 1.83509 / 26.1 | element 14 |
| 24 | -17.3647 | d24 | air |  |
| 25 | 45.7516 | 1.708 | 1.92286 / 20.9 | element 15 |
| 26 | -29.3397 | 0.8 | 1.88202 / 37.2 | element 16 |
| 27 | 12.1192 | d27 | air | asphere |
| 28 | -88.0834 | 5.999 | 1.58597 / 39.1 | element 17, asphere |
| 29 | -10.0492 | 0.7 | 1.9998 / 26.5 | element 18 |
| 30 | -21.5493 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.74947E-05 | -2.09788E-07 | 8.93059E-10 | -1.6166E-12 |
| 19 | 0 | -6.64026E-05 | -6.57813E-07 | -6.05933E-09 | 2.74129E-11 |
| 22 | 0 | -7.2678E-05 | -2.21182E-07 | 1.30443E-08 | -2.55039E-10 |
| 27 | 0 | 2.82379E-05 | -1.51899E-07 | -5.45314E-09 | -1.86821E-11 |
| 28 | 0 | 7.70472E-05 | 7.88083E-07 | -7.69568E-09 | 7.00192E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.421 | mm | 0.0497 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.7 | mm | 0.0588 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0524 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 34.6215 | mm | 0.138 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.7 | mm | 0.0588 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.0842 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 96.4904 | mm | 0.386 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.7 | mm | 0.0588 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.2646 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 14.7959): printed BF 14.7 is nominal; the table's paraxial
  focus is 14.80.
