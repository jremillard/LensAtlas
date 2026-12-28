# Zoom lens, 9 elements, 3.34 to 15.559 mm, f/3.06 to 7.17

- lens: US9274326B2/embodiment-9
- source: US9274326B2
- example: Embodiment 9, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.34 to 15.559
- f_number: 3.06 to 7.17
- half_field_deg: 70.4 to 14.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 9 elements and 8 aspheric surfaces. The focal length is
3.34 to 15.559 mm at f/3.06 to 7.17, with a half field of 70.4 to 14.85 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.3396 | 3.05669 | 70.4003 | 11.7783 | 2.7343 | 1.7544 | 0.513846 |
| 2 | 7.2086 | 4.29141 | 30.3275 | 3.8537 | 5.2233 | 3.1038 | 0.518706 |
| 3 | 15.5586 | 7.17124 | 14.8526 | 0.5 | 15.0671 | 1.2 | 0.460939 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.3219 | 0.3 | 1.883 / 40.8 | element 1 |
| 2 | 6.6694 | 3 | air |  |
| 3 | 12.8316 | 0.3 | 1.8047 / 41 | element 2, asphere |
| 4 | 5.2387 | 0.8777 | air | asphere |
| 5 | 7.7845 | 1.6671 | 2.102 / 16.8 | element 3, asphere |
| 6 | 12.1612 | d6 | air | asphere |
| 7 | infinity | -0.2 | air | stop |
| 8 | 3.7911 | 2.8442 | 1.59282 / 68.6 | element 4 |
| 9 | -6.6405 | 0.4 | 2.00272 / 19.3 | element 5 |
| 10 | -13.0846 | 0.3378 | air |  |
| 11 | 3.8226 | 0.6 | 1.52996 / 55.8 | element 6, asphere |
| 12 | 2.652 | d12 | air | asphere |
| 13 | -18.9652 | 0.6 | 1.74993 / 45.4 | element 7 |
| 14 | -34.865 | 1.0064 | 1.62041 / 60.3 | element 8 |
| 15 | -11.521 | d15 | air |  |
| 16 | -7.0556 | 0.5936 | 1.52996 / 55.8 | element 9, asphere |
| 17 | -5.394 | 0.31 | air | asphere |
| 18 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.56617E-03 | 3.3167E-04 | -1.3972E-05 | 2.8968E-07 | -2.20732E-09 | 0 | 0 |
| 4 | 0 | -5.0394E-03 | 3.84671E-04 | -1.66594E-05 | 2.59018E-07 | 0 | 0 | 0 |
| 5 | 0 | -7.41635E-04 | 8.95148E-05 | -9.37771E-06 | 4.97634E-07 | -2.23696E-08 | 8.1529E-10 | -1.33199E-11 |
| 6 | 0 | -1.01145E-03 | 9.54127E-05 | -1.07452E-05 | 4.91533E-07 | -8.38432E-09 | 0 | 0 |
| 11 | 0 | -1.59441E-02 | -7.56365E-04 | -5.2585E-04 | 1.05299E-04 | 9.47513E-07 | 0 | 0 |
| 12 | 0 | -1.46982E-02 | -1.13171E-03 | -4.51063E-04 | 1.22256E-04 | 0 | 0 | 0 |
| 16 | 0 | 1.11848E-02 | -7.33191E-04 | 1.70486E-05 | -1.74139E-07 | 0 | 0 | 0 |
| 17 | 0 | 1.69848E-02 | -1.01313E-03 | 9.2244E-06 | 3.85349E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3396 | mm | 0.0134 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51372 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 70.4003 deg, position 1 | 3.52 | mm | 0.0704 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 7.2086 | mm | 0.0288 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51845 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.3275 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 15.5586 | mm | 0.0622 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4602 | mm | 0.00778 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.8526 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
