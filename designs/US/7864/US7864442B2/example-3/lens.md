# Zoom lens, 12 elements, 5.15 to 73.5 mm, f/3.6 to 5.61

- lens: US7864442B2/example-3
- source: US7864442B2
- example: Example 3, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 73.5
- f_number: 3.6 to 5.61
- half_field_deg: 38.4 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 12 elements and 4
aspheric surfaces. The focal length is 5.15 to 73.5 mm at f/3.6 to 5.61, with a half field of 38.4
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
| 1 | 5.15 | 3.6 | 38.4 | 0.612 | 32.669 | 3.298 | 3.7 | 0.367326 |
| 2 | 19.57 | 4.79 | 11 | 15.088 | 13.664 | 5.315 | 7.558 | 0.382728 |
| 3 | 73.5 | 5.61 | 3 | 25.236 | 0.872 | 7.186 | 9.302 | 0.370788 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.814 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 31.56 | 6.81 | 1.48749 / 70.4 | element 2 |
| 3 | -244.308 | 0.2 | air |  |
| 4 | 27.59 | 3.33 | 1.804 / 46.6 | element 3 |
| 5 | 80.342 | d5 | air |  |
| 6 | 81.585 | 0.9 | 1.83481 / 42.7 | element 4 |
| 7 | 8.243 | 6.1 | air |  |
| 8 | -21.408 | 0.8 | 1.51742 / 52.4 | element 5 |
| 9 | 11.472 | 2.37 | 1.92286 / 20.9 | element 6 |
| 10 | 32.598 | d10 | air |  |
| 11 | 24.128 | 1.31 | 1.883 / 40.8 | element 7 |
| 12 | -70.569 | 0.2 | air |  |
| 13 | infinity | 0.05 | air | stop |
| 14 | 11.082 | 2.36 | 1.51633 / 64.2 | element 8 |
| 15 | -11.082 | 2.95 | 1.80611 / 40.7 | element 9 |
| 16 | 7.215 | 2.39 | 1.58913 / 61.2 | element 10 |
| 17 | -11.95 | d17 | air |  |
| 18 | 33.591 | 1 | 1.607 / 27 | element 11, asphere |
| 19 | 7.201 | d19 | air | asphere |
| 20 | -39.371 | 2.31 | 1.525 / 56 | element 12, asphere |
| 21 | -8.515 | 1 | air | asphere |
| 22 | infinity | 0.5 | 1.5231 / 54 |  |
| 23 | infinity | 4.41 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 18 | 0 | -1.2693E-03 | 2.61822E-04 | -4.38475E-05 | 3.41503E-06 | -7.49444E-08 | 0 |
| 19 | 0 | -8.3274E-04 | 2.21082E-04 | -2.51488E-05 | 4.10754E-07 | 9.16286E-08 | 0 |
| 20 | 0 | 5.47686E-04 | 4.87263E-05 | -1.29603E-06 | 1.05508E-08 | -2.56629E-10 | 1.92806E-11 |
| 21 | 0 | 5.70308E-04 | 2.93265E-05 | 1.39433E-08 | 1.30545E-08 | -2.21295E-09 | 6.30045E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.4 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 19.57 | mm | 0.0783 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.0 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 73.5 | mm | 0.294 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.0 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
