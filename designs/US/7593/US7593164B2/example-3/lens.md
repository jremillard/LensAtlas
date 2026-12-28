# Zoom lens, 12 elements, 5.045 to 58.729 mm, f/2.85 to 3.63

- lens: US7593164B2/example-3
- source: US7593164B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.045 to 58.729
- f_number: 2.85 to 3.63
- half_field_deg: 38.69 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens system and image-sensing
apparatus having image shake correcting capability". It has 12 elements and 4 aspheric surfaces. The
focal length is 5.045 to 58.729 mm at f/2.85 to 3.63, with a half field of 38.69 to 3.7 degrees. The
table gives 3 positions.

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
| 1 | 5.045 | 2.85 | 38.694 | 0.5 | 23.4401 | 2 | 3.2457 | 1.198541 |
| 2 | 17.457 | 3.639 | 12.15 | 13.2599 | 8.3454 | 4.0937 | 5.9611 | 1.197768 |
| 3 | 58.729 | 3.631 | 3.697 | 24.6092 | 0.8201 | 3.0614 | 7.0705 | 1.198087 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.541 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 27.263 | 6 | 1.48749 / 70.45 | element 2 |
| 3 | 625.513 | 0.1 | air |  |
| 4 | 25.575 | 3.6 | 1.713 / 53.93 | element 3 |
| 5 | 73.822 | d5 | air |  |
| 6 | 68.258 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 9.313 | 4.6 | air |  |
| 8 | -23.877 | 0.7 | 1.713 / 53.93 | element 5 |
| 9 | 11.337 | 1.2 | air |  |
| 10 | 13.615 | 2.5 | 1.92286 / 20.88 | element 6 |
| 11 | 51.596 | d11 | air |  |
| 12 | 60.702 | 1.4 | 1.7725 / 49.65 | element 7 |
| 13 | -29.384 | 0.25 | air |  |
| 14 | infinity | 0.87 | air | stop |
| 15 | 11.418 | 3 | 1.60342 / 38 | element 8 |
| 16 | -8.031 | 2 | 1.8061 / 33.27 | element 9 |
| 17 | 5.139 | 3.7 | 1.717 / 47.99 | element 10 |
| 18 | -12.324 | d18 | air |  |
| 19 | 8.368 | 1.6 | 1.607 / 27.1 | element 11, asphere |
| 20 | 3.641 | d20 | air | asphere |
| 21 | 33.687 | 3.2 | 1.53048 / 55.72 | element 12, asphere |
| 22 | -9.41 | 2.91 | air | asphere |
| 23 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -2.3438E-03 | 8.7115E-05 | -3.0565E-06 | -1.0968E-08 |
| 20 | 0 | -4.4583E-03 | 8.1245E-05 | -1.3094E-05 | -4.646E-07 |
| 21 | 0 | 6.3402E-04 | 5.5287E-05 | -1.8789E-06 | 3.4962E-08 |
| 22 | 0 | 7.4232E-04 | 3.9793E-05 | -8.6467E-07 | 2.8748E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.045 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.694 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 17.457 | mm | 0.0698 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 58.729 | mm | 0.235 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
