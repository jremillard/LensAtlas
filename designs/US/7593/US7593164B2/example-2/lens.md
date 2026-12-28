# Zoom lens, 12 elements, 5.045 to 58.729 mm, f/2.85 to 3.75

- lens: US7593164B2/example-2
- source: US7593164B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.045 to 58.729
- f_number: 2.85 to 3.75
- half_field_deg: 38.69 to 3.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens system and image-sensing
apparatus having image shake correcting capability". It has 12 elements and 4 aspheric surfaces. The
focal length is 5.045 to 58.729 mm at f/2.85 to 3.75, with a half field of 38.69 to 3.73 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.045 | 2.85 | 38.686 | 0.5 | 23.8547 | 2 | 3.09 | 1.200936 |
| 2 | 17.457 | 3.664 | 12.354 | 13.8678 | 9.2381 | 3.9979 | 5.8834 | 1.201477 |
| 3 | 58.729 | 3.754 | 3.726 | 24.8824 | 0.7 | 4.1111 | 6.3599 | 1.201322 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.462 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 27.76 | 5.65 | 1.48749 / 70.45 | element 2 |
| 3 | 510.613 | 0.1 | air |  |
| 4 | 27.019 | 3.55 | 1.72916 / 54.66 | element 3 |
| 5 | 87.367 | d5 | air |  |
| 6 | 66.657 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 9.073 | 4.6 | air |  |
| 8 | -25.018 | 0.7 | 1.713 / 53.93 | element 5 |
| 9 | 11.568 | 0.993 | air |  |
| 10 | 13.519 | 2.4 | 1.92286 / 20.88 | element 6 |
| 11 | 49.92 | d11 | air |  |
| 12 | 25.934 | 1.5 | 1.816 / 46.55 | element 7 |
| 13 | -50.512 | 0.3 | air |  |
| 14 | infinity | 0.87 | air | stop |
| 15 | 11.524 | 2.5 | 1.62004 / 36.3 | element 8 |
| 16 | -8.716 | 2 | 1.8061 / 33.27 | element 9 |
| 17 | 5.329 | 3.8 | 1.6935 / 53.31 | element 10 |
| 18 | -13.644 | d18 | air |  |
| 19 | 7.864 | 1 | 1.607 / 27.1 | element 11, asphere |
| 20 | 3.523 | d20 | air | asphere |
| 21 | 15.538 | 3.9 | 1.53048 / 55.72 | element 12, asphere |
| 22 | -14.663 | 2.52 | air | asphere |
| 23 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -4.2538E-03 | 2.6299E-04 | -1.5905E-05 | 5.7811E-07 |
| 20 | 0 | -6.5216E-03 | 2.4943E-04 | -2.5208E-05 | -1.795E-07 |
| 21 | 0 | 6.9931E-04 | 3.7076E-05 | -1.2668E-06 | 2.1961E-08 |
| 22 | 0 | 6.1255E-04 | 2.3777E-05 | 1.9083E-07 | -3.1664E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.045 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.686 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 17.457 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 58.729 | mm | 0.235 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
