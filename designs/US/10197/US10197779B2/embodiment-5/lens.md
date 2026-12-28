# Wide-angle lens, 10 elements, 2.02 mm, f/2.4

- lens: US10197779B2/embodiment-5
- source: US10197779B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.02
- f_number: 2.4
- half_field_deg: 97
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 10 elements and 4 aspheric surfaces. The focal length is 2.02
mm at f/2.4, with a half field of 97 degrees.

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
- Half field: 97.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.144 | 1.2 | 1.804 / 46.6 | element 1 |
| 2 | 11.653 | 5.21 | air |  |
| 3 | 13.855 | 0.7 | 1.91082 / 35.3 | element 2 |
| 4 | 6.859 | 4.19 | air |  |
| 5 | 73.515 | 0.5 | 1.738 / 32.3 | element 3 |
| 6 | 5.907 | 2.74 | air |  |
| 7 | -19.819 | 0.45 | 1.59522 / 67.7 | element 4 |
| 8 | 9.142 | 1.38 | air |  |
| 9 | 14.767 | 0.45 | 1.95906 / 17.5 | element 5 |
| 10 | 7.462 | 4.52 | 2.00069 / 25.5 | element 6 |
| 11 | -13.22 | 6.79 | air |  |
| 12 | infinity | 1.4 | air | stop |
| 13 | 6.32 | 1.45 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -13.855 | 0.1 | air | asphere |
| 15 | 66.768 | 1.14 | 1.48749 / 70.2 | element 8 |
| 16 | -5.178 | 0.45 | 1.85478 / 24.8 | element 9 |
| 17 | 23.099 | 3.69 | air |  |
| 18 | 13.935 | 3.98 | 1.55332 / 71.7 | element 10, asphere |
| 19 | -4.756 | 1.2 | air | asphere |
| 20 | infinity | 1.5 | 1.5163 / 64.1 |  |
| 21 | infinity | 2.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.432378 | 2.29819E-03 | 3.0757E-04 | 4.46609E-05 | -7.05731E-06 |
| 14 | 2.72506 | 3.06342E-03 | 5.10637E-04 | 0 | 0 |
| 18 | -3.04798 | -6.21861E-04 | 2.90573E-05 | 1.09122E-06 | -3.89032E-08 |
| 19 | -3.38885 | -1.43938E-03 | 5.31066E-05 | 2.37243E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.02 | mm | 0.00808 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.28 | mm | 0.00912 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 4.36 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
