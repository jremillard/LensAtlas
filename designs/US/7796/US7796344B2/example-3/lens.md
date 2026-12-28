# Zoom lens, 13 elements, 41.33 to 194.527 mm, f/3.72 to 6

- lens: US7796344B2/example-3
- source: US7796344B2
- example: Numerical Example 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.33 to 194.527
- f_number: 3.72 to 6
- half_field_deg: 15.8 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 13 elements with spherical surfaces only. The focal length is
41.33 to 194.527 mm at f/3.72 to 6, with a half field of 15.8 to 3.19 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 41.3304 | 3.71919 | 15.7997 | 2.4969 | 17.1808 | 14.3097 | 24.0081 | 17.8096 |
| 2 | 89.7286 | 5.10373 | 6.9927 | 30.6249 | 2.6465 | 9.7475 | 14.2184 | 36.1716 |
| 3 | 194.5268 | 5.99992 | 3.1902 | 41.5125 | 13.0905 | 1.4834 | 2 | 53.7187 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.4259 | 1.1998 | 1.878 / 38.2 | element 1 |
| 2 | 46.7282 | 6.0069 | 1.497 / 81.6 | element 2 |
| 3 | 350.3843 | 0.1936 | air |  |
| 4 | 48.1705 | 5.8426 | 1.497 / 81.4 | element 3 |
| 5 | 1457.0962 | d5 | air |  |
| 6 | -201.1925 | 1 | 1.7567 / 36.3 | element 4 |
| 7 | 30.5142 | 9.3023 | air |  |
| 8 | 42.7868 | 2.1006 | 1.82027 / 29.7 | element 5 |
| 9 | -1708.7311 | d9 | air |  |
| 10 | -45.9427 | 0.7999 | 1.755 / 52.3 | element 6 |
| 11 | 13.1303 | 2.2231 | 1.84666 / 23.9 | element 7 |
| 12 | 37.4912 | 2.0007 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 258.9119 | 2.0942 | 1.5938 / 61.4 | element 8 |
| 15 | -31.3026 | 0.1992 | air |  |
| 16 | 269.9474 | 4.0865 | 1.5254 / 70.5 | element 9 |
| 17 | -18.7703 | 0.7996 | 1.83918 / 23.9 | element 10 |
| 18 | -167.7993 | 9.5266 | air |  |
| 19 | -366.5887 | 3.0991 | 1.497 / 81.6 | element 11 |
| 20 | -32.5503 | 0.2002 | air |  |
| 21 | 48.7851 | 2.4773 | 1.71852 / 33.5 | element 12 |
| 22 | -551.0254 | d22 | air |  |
| 23 | 123.8526 | 0.7743 | 1.71371 / 54.5 | element 13 |
| 24 | 27.8044 | d24 | air |  |
| 25 | infinity | 4.1999 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.20462 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.3304 | mm | 0.165 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.20462 | mm | 0.0207 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.7997 deg, position 1 | 11.03 | mm | 0.221 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 89.7286 | mm | 0.359 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2403 | mm | 0.0449 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.9927 deg, position 2 | 11.03 | mm | 0.221 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 194.5268 | mm | 0.778 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.3062 | mm | 0.0973 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.1902 deg, position 3 | 11.03 | mm | 0.221 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
