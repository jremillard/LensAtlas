# Telephoto lens, 14 elements, 106.55 mm, f/6.49

- lens: US12601898B2/example-3
- source: US12601898B2
- example: Example 3, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 106.55
- f_number: 6.49
- half_field_deg: 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 14 elements with spherical surfaces only. The focal length is 106.55 mm at f/6.49, with a half
field of 11.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.8459 | 1.6901 | 1.91082 / 35.25 | element 1 |
| 2 | 118.7353 | 0.241 | air |  |
| 3 | 20.807 | 3.1975 | 1.497 / 81.54 | element 2 |
| 4 | 143.8807 | 1.1299 | air |  |
| 5 | -58.5372 | 1.1918 | 1.744 / 44.9 | element 3 |
| 6 | 63.8317 | 2.5103 | 1.61772 / 49.81 | element 4 |
| 7 | -48.7631 | 0.9732 | air |  |
| 8 | 36.1443 | 1.5576 | 1.91082 / 35.25 | element 5 |
| 9 | 12.5191 | 2.9269 | 1.497 / 81.54 | element 6 |
| 10 | 161.853 | 1.1838 | air |  |
| 11 | infinity | 1.1838 | air | stop |
| 12 | 32.6928 | 3.9614 | 1.58267 / 46.61 | element 7 |
| 13 | -145.3491 | 0.7893 | 1.72916 / 54.67 | element 8 |
| 14 | 21.1745 | 5.6462 | air |  |
| 15 | -36.1318 | 1.407 | 2.0033 / 28.32 | element 9 |
| 16 | -14.1613 | 1.1915 | 1.816 / 46.55 | element 10 |
| 17 | 33.4598 | 2.1918 | air |  |
| 18 | 27.9021 | 2.9994 | 1.57957 / 53.74 | element 11 |
| 19 | -18.1158 | 1.1837 | 1.717 / 47.92 | element 12 |
| 20 | 2482.915 | 9.3643 | air |  |
| 21 | 62.7554 | 3.6648 | 1.77047 / 29.74 | element 13 |
| 22 | -47.5902 | 13.2688 | air |  |
| 23 | -22.6381 | 1.1042 | 1.94595 / 17.98 | element 14 |
| 24 | -48.726 | 22.314 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 106.55 | mm | 0.426 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 11.1 deg | 21.579 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
