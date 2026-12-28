# Zoom lens, 12 elements, 15.528 to 33.905 mm, f/4.12

- lens: US12085700B2/example-4
- source: US12085700B2
- example: Example 4, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.528 to 33.905
- f_number: 4.12
- half_field_deg: 55.34 to 32.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging optical
system, image capture device, and camera system". It has 12 elements and 6 aspheric surfaces. The
focal length is 15.528 to 33.905 mm at f/4.12, with a half field of 55.34 to 32.73 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 15.5281 | 4.12286 | 55.3379 | 30.9559 | 0.5539 | 6.1245 | 16.417935 |
| 2 | 22.9443 | 4.11167 | 43.2568 | 13.0941 | 0.7541 | 6.8905 | 24.9417 |
| 3 | 33.9047 | 4.12323 | 32.7326 | 1 | 0.9646 | 7.9465 | 37.766368 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.8535 | 2.5 | 1.772 / 50 | element 1 |
| 2 | 17.2952 | 4.8859 | air | asphere |
| 3 | 30.1552 | 2.6 | 1.59349 / 67 | element 2 |
| 4 | 17.0441 | 13.1202 | air | asphere |
| 5 | -36.3444 | 1.5146 | 1.497 / 81.6 | element 3 |
| 6 | -389.24 | 1.104 | air |  |
| 7 | 67.8567 | 4.1212 | 1.90007 / 31.6 | element 4 |
| 8 | -196.54 | d8 | air |  |
| 9 | 24.3989 | 5.7566 | 1.67731 / 51.2 | element 5, asphere |
| 10 | -80.5765 | 7.0397 | air | asphere |
| 11 | infinity | 2 | air | stop |
| 12 | 51.8517 | 0.8 | 1.90534 / 28.5 | element 6 |
| 13 | 9.903 | 4.4765 | 1.55032 / 75.5 | element 7 |
| 14 | 48.1254 | 3.8768 | air |  |
| 15 | 35.0593 | 3.8425 | 1.5225 / 62.2 | element 8, asphere |
| 16 | -22.7102 | d16 | air | asphere |
| 17 | 80.324 | 3.9661 | 1.94595 / 18 | element 9 |
| 18 | -29.7449 | 0.8 | 1.91197 / 29 | element 10 |
| 19 | 25.9338 | d19 | air |  |
| 20 | 93.1399 | 6.4519 | 1.51742 / 52.1 | element 11 |
| 21 | -20.0027 | 0.5733 | air |  |
| 22 | -20.9185 | 1.2 | 2.001 / 29.1 | element 12 |
| 23 | -48.4755 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.358267 | -9.15352E-06 | -3.04869E-08 | 5.17656E-11 | -5.8373E-14 | 0 |
| 4 | -0.681848 | 1.18647E-05 | 6.02074E-08 | -1.64779E-10 | 3.41275E-13 | -1.18051E-15 |
| 9 | 0 | -1.59737E-05 | 4.22899E-09 | -1.12452E-09 | 9.6897E-12 | -5.21763E-14 |
| 10 | 0 | -3.92901E-06 | -5.04988E-09 | -7.84222E-10 | 6.21383E-12 | -3.81477E-14 |
| 15 | 0 | -2.6773E-05 | -1.61366E-07 | 1.37044E-09 | -1.70621E-11 | 0 |
| 16 | 0 | -2.47175E-05 | -3.01029E-07 | 1.48213E-09 | -2.91517E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.5281 | mm | 0.0621 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.41731 | mm | 0.0657 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.3379 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 22.9443 | mm | 0.0918 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.94077 | mm | 0.0998 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 33.9047 | mm | 0.136 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.76484 | mm | 0.151 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
