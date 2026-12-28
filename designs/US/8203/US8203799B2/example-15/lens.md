# Zoom lens, 15 elements, 5.117 to 24.947 mm, f/3.42 to 4.9

- lens: US8203799B2/example-15
- source: US8203799B2
- example: Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.117 to 24.947
- f_number: 3.42 to 4.9
- half_field_deg: 40.5 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 15 elements and 6 aspheric surfaces.
The focal length is 5.117 to 24.947 mm at f/3.42 to 4.9, with a half field of 40.5 to 8.6 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d19 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.11674 | 3.4193 | 40.5 | 0.37543 | 10.1445 | 5.04206 | 2.48587 | 2.60168 |
| 2 | 10.93691 | 4.5117 | 19.4 | 4.83991 | 5.68758 | 2.03832 | 6.88748 | 1.20048 |
| 3 | 24.94675 | 4.9 | 8.6 | 10.13208 | 0.38771 | 0.95887 | 8.19261 | 0.9784 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.7309 | 0.9 | 2.14352 / 17.77 | element 1 |
| 2 | 621.5701 | 0.3 | air |  |
| 3 | infinity | 9 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 20.9932 | 0.7 | 1.62263 / 58.16 | element 2, asphere |
| 6 | 20.9932 | 0.1 | 1.63387 / 23.38 | element 3, asphere |
| 7 | 20.7303 | 2.8 | 2.043 / 39 | element 4 |
| 8 | -30.2924 | d8 | air |  |
| 9 | 16.5838 | 0.5 | 1.883 / 40.76 | element 5 |
| 10 | 4.746 | 2.2 | air |  |
| 11 | -48.023 | 0.6 | 1.53071 / 55.69 | element 6, asphere |
| 12 | 11.4647 | 0.5 | 1.63387 / 23.38 | element 7 |
| 13 | 35.8884 | 0.6 | 1.53071 / 55.69 | element 8 |
| 14 | 7.6215 | 0.5 | air | asphere |
| 15 | 18.2837 | 1.1 | 1.84666 / 23.78 | element 9 |
| 16 | -80.2498 | d16 | air |  |
| 17 | 10.3908 | 1.1 | 1.58313 / 59.38 | element 10 |
| 18 | 55.6108 | 0.7 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 6.1157 | 2.3 | 1.51633 / 64.14 | element 11, asphere |
| 21 | 32.5083 | 0.5 | 1.92286 / 20.88 | element 12 |
| 22 | 14.8826 | 2 | 1.51633 / 64.14 | element 13 |
| 23 | -8.2511 | 2 | air | asphere |
| 24 | 8.9582 | 0.6 | 1.92286 / 20.88 | element 14 |
| 25 | 3.3887 | d25 | air |  |
| 26 | -21.9007 | 2 | 1.51633 / 64.14 | element 15 |
| 27 | -6.5555 | d27 | air |  |
| 28 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.38479 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.72E-05 | -2.1549E-07 | 5.5177E-09 | -8.4879E-11 |
| 6 | 0 | -1.907E-04 | 1.3212E-06 | 1.299E-08 | 0 |
| 11 | 11.1716 | -2.4606E-03 | 1.4463E-04 | -5.0545E-06 | 6.4239E-08 |
| 14 | -6.9788 | -1.41E-03 | 1.127E-04 | -5.7367E-06 | 1.0219E-07 |
| 20 | 1.2365 | -1.5144E-03 | -4.4742E-05 | 3.0444E-07 | -3.7998E-07 |
| 23 | 0 | 1.0634E-03 | -5.073E-05 | 2.1658E-06 | -2.9025E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11674 | mm | 0.0205 | printed | TABLE-US-00015 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.38479 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 10.93691 | mm | 0.0437 | printed | TABLE-US-00015 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.38583 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.4 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 24.94675 | mm | 0.0998 | printed | TABLE-US-00015 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.38455 | mm | 0.0125 | printed | TABLE-US-00015 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.6 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
