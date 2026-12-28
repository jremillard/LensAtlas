# Wide-angle lens, 14 elements, 16.783 mm, f/1.88

- lens: US12326546B2/example-2
- source: US12326546B2
- example: Example 2, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.783
- f_number: 1.88
- half_field_deg: 52.19
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 14 elements and 6 aspheric
surfaces. The focal length is 16.783 mm at f/1.88, with a half field of 52.19 degrees.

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
- Half field: 52.193 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.843 | 5.7211 | 1.6 / 42.5 | element 1 |
| 2 | 91.9564 | 2.0698 | air |  |
| 3 | 44.4694 | 1 | 2.001 / 29.1 | element 2 |
| 4 | 13.6355 | 5.5303 | air |  |
| 5 | 25.2832 | 1 | 1.59282 / 68.6 | element 3 |
| 6 | 15.0521 | 4.4138 | air |  |
| 7 | 68.243 | 1 | 1.437 / 95.1 | element 4 |
| 8 | 27.0668 | 3.4423 | air |  |
| 9 | 1022.6551 | 9.1252 | 2.001 / 29.1 | element 5 |
| 10 | -30.429 | 2.6271 | air |  |
| 11 | -11.0311 | 2.5587 | 1.58699 / 59.5 | element 6, asphere |
| 12 | -16.5763 | 3.368 | air | asphere |
| 13 | infinity | 3.5901 | air | stop |
| 14 | 38.5424 | 5.8745 | 1.59282 / 68.6 | element 7 |
| 15 | -38.6003 | 1.614 | air |  |
| 16 | 36.0489 | 1 | 1.91082 / 35.2 | element 8 |
| 17 | 13.7201 | 0.01 | 1.56732 / 42.8 | element 9 |
| 18 | 13.7201 | 7.2573 | 1.55032 / 75.5 | element 10 |
| 19 | -186.9828 | 2.6754 | air |  |
| 20 | 158.4555 | 4.5496 | 1.55332 / 71.7 | element 11, asphere |
| 21 | -28.2645 | 1.9091 | air | asphere |
| 22 | -40.8969 | 2.8496 | 1.80998 / 40.9 | element 12, asphere |
| 23 | 312.7381 | 6.6243 | air | asphere |
| 24 | 63.045 | 8.9169 | 1.59282 / 68.6 | element 13 |
| 25 | -26.2804 | 0.3668 | air |  |
| 26 | -53.9077 | 3.0232 | 2.00069 / 25.5 | element 14 |
| 27 | 100.8489 | 12.383283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.581264 | 2.78852E-04 | -8.15421E-07 | 2.8852E-09 | 0 |
| 12 | 0.0853914 | 2.30186E-04 | -4.48622E-07 | 7.92008E-10 | 4.32486E-12 |
| 20 | 0 | 2.97924E-05 | -2.50285E-07 | 8.33583E-10 | 5.40636E-13 |
| 21 | 0 | 5.83074E-05 | -5.702E-07 | 3.1808E-09 | -7.9045E-12 |
| 22 | -0.75483 | 1.68171E-04 | -8.58948E-07 | 3.60406E-09 | -9.50933E-12 |
| 23 | 1 | 1.69256E-04 | -3.36321E-07 | 6.04185E-10 | -4.185E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.7829 | mm | 0.0671 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 12.3986 | mm | 0.0496 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.193 deg | 19.496 | mm | 0.39 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
