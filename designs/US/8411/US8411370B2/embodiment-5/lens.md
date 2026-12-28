# Zoom lens, 13 elements, 4.78 to 85.6 mm, f/3.24 to 5.77

- lens: US8411370B2/embodiment-5
- source: US8411370B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.78 to 85.6
- f_number: 3.24 to 5.77
- half_field_deg: 40.64 to 2.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 6 aspheric surfaces. The focal length is 4.78 to 85.6 mm at f/3.24 to 5.77, with a half
field of 40.64 to 2.56 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.78 | 3.24 | 40.64 | 0.35 | 17.65 | 6.8 | 3.391 | 4.72 |
| 2 | 15.91 | 4.17 | 13.51 | 13.712 | 6.952 | 3.048 | 10.626 | 7.745 |
| 3 | 85.6 | 5.77 | 2.56 | 27.775 | 0.45 | 0.7 | 23.196 | 5.016 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.839 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 33.06 | 4.63 | 1.497 / 81.608 | element 2 |
| 3 | -142.539 | 0.15 | air |  |
| 4 | 27.031 | 2.72 | 1.72916 / 54.674 | element 3 |
| 5 | 60.77 | d5 | air |  |
| 6 | 80.266 | 0.3 | 1.8208 / 42.706 | element 4, asphere |
| 7 | 6.525 | 2.824 | air | asphere |
| 8 | -20.632 | 0.45 | 1.755 / 52.321 | element 5 |
| 9 | 9.135 | 0.25 | air |  |
| 10 | 7.116 | 1.74 | 2.0017 / 19.324 | element 6, asphere |
| 11 | 16.8 | d11 | air | asphere |
| 12 | infinity | 0 | air | stop in the patent, stop |
| 13 | 6.302 | 1.467 | 1.497 / 81.608 | element 7 |
| 14 | -106.451 | 1.65 | air |  |
| 15 | 11.208 | 1.2 | 1.7433 / 49.326 | element 8, asphere |
| 16 | -40.604 | 0.4 | 1.8061 / 33.269 | element 9 |
| 17 | 7.642 | d17 | air |  |
| 18 | 25.797 | 1.433 | 1.72 / 43.69 | element 10 |
| 19 | -13.8 | 0.35 | 1.84666 / 23.778 | element 11 |
| 20 | -39.659 | d20 | air |  |
| 21 | 14.66 | 1.595 | 1.6935 / 53.201 | element 12, asphere |
| 22 | -63.308 | 0.4 | 1.7495 / 35.041 | element 13 |
| 23 | 40 | d23 | air |  |
| 24 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.39144E-04 | -4.75395E-06 | -9.09618E-08 | 1.4512E-09 |
| 7 | 0 | -1.80011E-04 | 1.40828E-05 | 1.43241E-07 | -1.38184E-08 |
| 10 | -2.33597 | -6.7567E-04 | 2.81089E-05 | -5.23368E-07 | 0 |
| 11 | 0 | -9.62886E-04 | 2.52024E-05 | -8.81277E-07 | 9.10039E-09 |
| 15 | 0 | -6.1804E-04 | -8.14747E-06 | -1.0301E-06 | 0 |
| 21 | 0 | -4.40212E-05 | 3.15897E-06 | -1.19731E-07 | 2.1577E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.78 | mm | 0.0191 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 15.91 | mm | 0.0636 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 85.6 | mm | 0.342 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
