# Zoom lens, 12 elements, 5.15 to 73.5 mm, f/3.59 to 5.6

- lens: US7864442B2/example-2
- source: US7864442B2
- example: Example 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 73.5
- f_number: 3.59 to 5.6
- half_field_deg: 38.4 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 12 elements and 4
aspheric surfaces. The focal length is 5.15 to 73.5 mm at f/3.59 to 5.6, with a half field of 38.4
to 3 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.59 | 38.4 | 0.6 | 32.658 | 3.298 | 3.702 | 0.609329 |
| 2 | 19.4 | 4.8 | 11.2 | 15.033 | 13.902 | 5.219 | 7.524 | 0.621002 |
| 3 | 73.5 | 5.6 | 3 | 25.28 | 0.867 | 7.285 | 8.846 | 0.613067 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.546 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 31.546 | 6.85 | 1.48749 / 70.4 | element 2 |
| 3 | -240.035 | 0.2 | air |  |
| 4 | 26.948 | 3.33 | 1.804 / 46.6 | element 3 |
| 5 | 73.546 | d5 | air |  |
| 6 | 73.546 | 0.9 | 1.83481 / 42.7 | element 4 |
| 7 | 8.155 | 6.17 | air |  |
| 8 | -20.92 | 0.8 | 1.51742 / 52.4 | element 5 |
| 9 | 11.694 | 2.31 | 1.92286 / 20.9 | element 6 |
| 10 | 33.778 | d10 | air |  |
| 11 | 21.169 | 1.37 | 1.883 / 40.8 | element 7 |
| 12 | -69.694 | 0.2 | air |  |
| 13 | infinity | 0.05 | air | stop |
| 14 | 11.835 | 2.17 | 1.51633 / 64.2 | element 8 |
| 15 | -11.835 | 3.05 | 1.8044 / 39.6 | element 9 |
| 16 | 7.249 | 2.74 | 1.58913 / 61.2 | element 10 |
| 17 | -13.002 | d17 | air |  |
| 18 | 25.791 | 1 | 1.607 / 27 | element 11, asphere |
| 19 | 6.541 | d19 | air | asphere |
| 20 | -27.641 | 2.21 | 1.525 / 56 | element 12, asphere |
| 21 | -7.588 | 1 | air | asphere |
| 22 | infinity | 0.5 | 1.5231 / 54 |  |
| 23 | infinity | 3.69 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 18 | 0 | -1.21253E-03 | 2.22342E-04 | -4.02745E-05 | 3.23933E-06 | -6.79369E-08 | 0 |
| 19 | 0 | -7.25511E-04 | 1.79029E-04 | -2.25504E-05 | 3.6314E-07 | 9.66694E-08 | 0 |
| 20 | 0 | 4.86908E-04 | 5.6134E-05 | -1.98535E-06 | 2.35391E-08 | -1.35935E-10 | 1.80769E-12 |
| 21 | 0 | 5.85782E-04 | 2.83574E-05 | 9.1634E-08 | -8.40465E-09 | -1.21404E-09 | 3.31947E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.4 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 19.4 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.2 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 73.5 | mm | 0.294 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.0 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
