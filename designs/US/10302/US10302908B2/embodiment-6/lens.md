# Wide-angle lens, 6 elements, 2.869 mm, f/2

- lens: US10302908B2/embodiment-6
- source: US10302908B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.869
- f_number: 2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical image
capturing system". It has 6 elements and 10 aspheric surfaces. The focal length is 2.869 mm at f/2,
with a half field of 70 degrees.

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
- Half field: 69.998 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.35889 | 0.788716 | 1.59349 / 67 | element 1 |
| 2 | 6.43828 | 0.731283 | air |  |
| 3 | 10.09285 | 0.886783 | 1.55 / 56.5 | element 2, asphere |
| 4 | 2.34867 | 1.590543 | air | asphere |
| 5 | 4.691 | 4.19702 | 1.632 / 23.4 | element 3, asphere |
| 6 | 6.10157 | 0.72414 | air | asphere |
| 7 | infinity | 0.654121 | air | stop |
| 8 | -46.9581 | 1.429055 | 1.565 / 58 | element 4, asphere |
| 9 | -3.32137 | 0.05 | air | asphere |
| 10 | 7.6383 | 3.316302 | 1.565 / 58 | element 5, asphere |
| 11 | -3.59396 | 0.098151 | air | asphere |
| 12 | -3.48229 | 1.187266 | 1.65 / 21.4 | element 6, asphere |
| 13 | -8.77036 | 0.5 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 2.996603 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.392113 | 8.98932E-04 | 9.97497E-07 | -3.78557E-07 | -5.77969E-08 |
| 4 | -0.674649 | -4.25914E-03 | 2.31864E-04 | 2.8045E-05 | -3.21048E-06 |
| 5 | -3.600945 | 8.70946E-04 | 1.87036E-04 | -1.44339E-05 | 8.96235E-07 |
| 6 | 9.859646 | 3.87303E-03 | 7.51924E-04 | 6.00033E-06 | 6.36217E-05 |
| 8 | 48.834336 | -1.72252E-03 | -4.26183E-04 | -1.86984E-05 | 4.89675E-06 |
| 9 | 0.598662 | -1.22424E-03 | -2.84805E-04 | 2.0347E-05 | -4.92982E-06 |
| 10 | -0.950557 | -4.4367E-04 | -2.35935E-05 | -6.30611E-08 | 1.2079E-07 |
| 11 | -0.210991 | -6.67977E-04 | 2.14176E-04 | -3.96553E-06 | 8.25297E-07 |
| 12 | -0.176816 | 5.31156E-04 | -8.00344E-05 | 2.06508E-05 | 8.26272E-07 |
| 13 | -18.771657 | 1.81487E-03 | -7.76859E-06 | -1.60684E-05 | 7.60731E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.869 | mm | 0.0115 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.7042 | mm | 0.102 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.78295 | mm | 0.0463 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.7671 | mm | 0.118 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.23226 | mm | 0.0499 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.82773 | mm | 0.0386 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.67121 | mm | 0.0774 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 14.9178): patent computes focal lengths at its 555 nm
  reference wavelength; the table's indices are d-line (about 1% for high-dispersion elements).
