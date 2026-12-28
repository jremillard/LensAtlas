# Zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.83

- lens: US8873145B2/embodiment-3
- source: US8873145B2
- example: Embodiment 3, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.531
- f_number: 3.64 to 5.83
- half_field_deg: 40.04 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 8 aspheric surfaces. The focal length is 14.49
to 40.531 mm at f/3.64 to 5.83, with a half field of 40.04 to 14.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4901 | 3.64071 | 40.0415 | 19.891 | 2.0851 | 6.0209 | 14.198921 |
| 2 | 24.2342 | 5.61622 | 24.2608 | 7.8964 | 6.2368 | 7.4374 | 14.198834 |
| 3 | 40.531 | 5.82508 | 14.6953 | 0.6 | 12.9483 | 9.2111 | 14.198546 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.9529 | 0.75 | 1.91082 / 35.2 | element 1 |
| 2 | 9.6834 | 5.3616 | air |  |
| 3 | -20.9175 | 0.45 | 1.587 / 59.6 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 30.8592 | 1.4006 | 1.94595 / 18 | element 3 |
| 6 | 108.7375 | d6 | air |  |
| 7 | 12.2206 | 2.0867 | 1.772 / 50 | element 4, asphere |
| 8 | -175.2392 | 1 | air | asphere |
| 9 | infinity | 2.1802 | air | stop |
| 10 | 42.7772 | 0.888 | 1.8061 / 33.3 | element 5 |
| 11 | 7.0441 | 2.6343 | 1.497 / 81.6 | element 6 |
| 12 | -27.7411 | 1.5 | air |  |
| 13 | 42.8322 | 1.2624 | 1.53172 / 48.8 | element 7 |
| 14 | -187.4151 | d14 | air |  |
| 15 | -170.8243 | 0.3 | 1.81 / 41 | element 8, asphere |
| 16 | 13.2541 | d16 | air | asphere |
| 17 | 46.4947 | 3.359 | 1.81 / 41 | element 9, asphere |
| 18 | -48.2446 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.63595E-05 | -3.19787E-06 | 4.09143E-08 | -3.1391E-10 |
| 4 | 0 | 3.22844E-05 | -3.20115E-06 | 3.85913E-08 | -2.66774E-10 |
| 7 | 0 | -3.92339E-05 | 1.22973E-06 | -5.24235E-08 | 7.16376E-10 |
| 8 | 0 | 4.09613E-05 | 1.03157E-06 | -5.09944E-08 | 7.51159E-10 |
| 15 | 0 | 1E-04 | -6.27981E-06 | 8.88161E-08 | 7.45405E-10 |
| 16 | 0 | 1.2271E-04 | -6.14051E-06 | 6.01927E-08 | 6.95254E-10 |
| 17 | 0 | -2.41617E-05 | 4.98444E-07 | -1.27894E-09 | -2.92241E-11 |
| 18 | 0 | -3.55426E-05 | 1.6071E-07 | 4.10201E-09 | -5.32485E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4901 | mm | 0.058 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.0415 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 24.2342 | mm | 0.0969 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 40.531 | mm | 0.162 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
