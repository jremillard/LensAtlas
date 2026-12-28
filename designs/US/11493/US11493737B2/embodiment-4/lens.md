# Wide-angle lens, 7 elements, 6.342 mm, f/1.4

- lens: US11493737B2/embodiment-4
- source: US11493737B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.342
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.342 mm at
f/1.4, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.060806348 | 0.464 | 2.001 / 29.13 | element 1, asphere |
| 2 | -32.69610345 | 0.042 | air | asphere |
| 3 | infinity | 0.013 | air | stop |
| 4 | -48.41379813 | 0.302 | 1.607 / 26.6 | element 2, asphere |
| 5 | 5.502597319 | 0.614 | air | asphere |
| 6 | 23.55198437 | 1.87 | 1.565 / 58 | element 3, asphere |
| 7 | -5.120686895 | 0.05 | air | asphere |
| 8 | -43.90396444 | 0.733 | 1.661 / 20.4 | element 4, asphere |
| 9 | 20.01626531 | 0.768 | air | asphere |
| 10 | -5.250110051 | 1.614 | 1.565 / 58 | element 5, asphere |
| 11 | -4.99927293 | 0.05 | air | asphere |
| 12 | -4.090879102 | 1.426 | 1.565 / 58 | element 6, asphere |
| 13 | -2.643227385 | 0.05 | air | asphere |
| 14 | 3.544063947 | 1.502 | 1.661 / 20.4 | element 7, asphere |
| 15 | 2.120957399 | 1.8 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.6632346 | -8.751125E-04 | 3.326652E-04 | -1.385626E-04 | 1.135853E-05 |
| 2 | 46.08319 | 1.13103E-02 | -2.443774E-03 | 2.77998E-04 | -9.213627E-06 |
| 4 | 50 | 1.558936E-02 | -4.720184E-03 | 8.290451E-04 | -4.940385E-05 |
| 5 | -1.069464 | -4.672758E-03 | 7.261899E-05 | 2.817648E-05 | -1.989951E-06 |
| 6 | 15.982 | -1.418853E-03 | -3.443427E-04 | 1.149256E-05 | -1.138589E-05 |
| 7 | 1.735827 | -2.904622E-03 | 8.879534E-06 | 1.195794E-05 | -1.82128E-06 |
| 8 | -50 | -9.060118E-03 | -6.059265E-04 | -6.913598E-06 | 6.04472E-06 |
| 9 | -17.2697 | -2.7664E-03 | -5.724507E-04 | 4.245697E-05 | -3.393583E-07 |
| 10 | -0.9324283 | 1.217035E-04 | -6.331365E-04 | 8.659758E-05 | -2.481574E-06 |
| 11 | -0.4477778 | -1.565971E-03 | -2.035113E-04 | 1.478901E-05 | -5.429445E-08 |
| 12 | -0.7095487 | 6.176266E-03 | -1.819286E-04 | 2.691317E-06 | -8.142693E-07 |
| 13 | -0.9586706 | 5.859864E-03 | -2.198466E-05 | -6.759165E-06 | -1.722853E-07 |
| 14 | -4.489939 | -2.389821E-03 | -8.691246E-05 | 5.084918E-06 | -1.110144E-07 |
| 15 | -3.168316 | -2.720577E-03 | 6.75915E-05 | -8.812636E-07 | 1.181828E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3416 | mm | 0.0254 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.457 | mm | 0.0517 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.068 | mm | 0.0645 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.6 | mm | 0.0608 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.524 | mm | 0.164 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 55.468 | mm | 0.444 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.716 | mm | 0.0777 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -13.713 | mm | 0.11 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -20.7047): printed -20.524 vs -20.705 from the data;
  matches n about 1.667 instead of the printed 1.661.
