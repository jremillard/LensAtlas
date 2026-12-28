# Zoom lens, 12 elements, 5.025 to 47.897 mm, f/2.91 to 5.95

- lens: US8203799B2/example-9
- source: US8203799B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.025 to 47.897
- f_number: 2.91 to 5.95
- half_field_deg: 41.3 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 12 elements and 7 aspheric surfaces.
The focal length is 5.025 to 47.897 mm at f/2.91 to 5.95, with a half field of 41.3 to 4.6 degrees.
The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.02526 | 2.9056 | 41.3 | 0.2478 | 11.11782 | 5.56475 | 1.8 |
| 2 | 14.48273 | 3.9846 | 14.8 | 6.73631 | 4.3209 | 6.02679 | 6.37278 |
| 3 | 47.89662 | 5.95 | 4.6 | 12.97844 | 0.7 | 18.97111 | 2.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.0356 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 12.6897 | 3.2 | 1.62263 / 58.16 | element 2 |
| 3 | -250.1962 | d3 | air | asphere |
| 4 | 136.5974 | 0.75 | 1.883 / 40.76 | element 3 |
| 5 | 5.0272 | 2.4 | air |  |
| 6 | -48.0566 | 0.6 | 1.53071 / 55.69 | element 4, asphere |
| 7 | 4.5057 | 0.6 | 1.63387 / 23.38 | element 5, asphere |
| 8 | 10 | 0.6 | 1.53071 / 55.69 | element 6 |
| 9 | 8.9701 | 0.1 | air | asphere |
| 10 | 8.1257 | 1.3931 | 1.8081 / 22.76 | element 7 |
| 11 | 15.9797 | d11 | air |  |
| 12 | infinity | -0.3 | air | stop |
| 13 | 4.6836 | 1.6 | 1.58313 / 59.38 | element 8, asphere |
| 14 | -12.8138 | 0.1 | air | asphere |
| 15 | 4.6438 | 1.25 | 1.6968 / 55.53 | element 9 |
| 16 | 10.2789 | 0.3 | 2.00069 / 25.46 | element 10 |
| 17 | 3.0745 | d17 | air |  |
| 18 | 12.5595 | 1.4 | 1.6968 / 55.53 | element 11 |
| 19 | 33.4445 | d19 | air |  |
| 20 | -506.3573 | 1.5 | 1.53071 / 55.69 | element 12, asphere |
| 21 | -17.2681 | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5565 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.1969E-05 | 2.0606E-07 | -5.2198E-09 | 3.9225E-11 |
| 6 | 143.8251 | 2.0897E-04 | 8.2434E-06 | -1.8399E-06 | 1.0612E-07 |
| 7 | 0 | -3.4226E-03 | 0 | 0 | 0 |
| 9 | -17.2097 | 2.1402E-03 | -1.6869E-04 | 8.8842E-06 | -2.1293E-07 |
| 13 | -0.0886 | -1.0826E-03 | 2.531E-05 | -9.8053E-06 | 6.5783E-07 |
| 14 | -15.2991 | -2.1691E-04 | 5.9357E-05 | -1.2317E-05 | 1.0601E-06 |
| 20 | 0 | -1.2881E-03 | 1.4919E-04 | -5.8995E-06 | 9.344E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.02526 | mm | 0.0201 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.05651 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.3 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 14.48273 | mm | 0.0579 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.05502 | mm | 0.00724 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.8 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 47.89662 | mm | 0.192 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.05522 | mm | 0.0239 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.6 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_1` (calculated 0.55589), `bf_2` (calculated 0.553783), `bf_3` (calculated
  0.552371): printed BF 0.0565/0.0550/0.0552 has a misplaced zero; last space 0.5565 agrees with the
  total length 36.58 and the paraxial focus 0.556.
