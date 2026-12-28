# Wide-angle lens, 7 elements, 3.258 mm, f/1.4

- lens: US9989739B2/table-29
- source: US9989739B2
- example: Table 29, TABLE-US-00029 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.258
- f_number: 1.4
- half_field_deg: 85.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 6 aspheric surfaces. The focal length is 3.258 mm at f/1.4,
with a half field of 85.95 degrees.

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
- Half field: 85.9475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.54455294 | 1.817 | 1.639 / 44.87 | element 1 |
| 2 | 9.563703538 | 3.906 | air |  |
| 3 | 10.51599957 | 1.6 | 1.565 / 58 | element 2, asphere |
| 4 | 3.722990307 | 5.905 | air | asphere |
| 5 | -441.4045693 | 10.282 | 1.921 / 23.96 | element 3 |
| 6 | -15.60164985 | 1.766 | air |  |
| 7 | infinity | 3.181 | air | stop |
| 8 | 13.30977409 | 4.441 | 1.497 / 81.61 | element 4 |
| 9 | -10.79480938 | 0.05 | air |  |
| 10 | -36.99013018 | 2.399 | 1.65 / 21.4 | element 5, asphere |
| 11 | 7.791978477 | 0.249 | air | asphere |
| 12 | 11.90107334 | 4.804 | 1.497 / 81.61 | element 6 |
| 13 | -15.75969418 | 0.05 | air |  |
| 14 | 8.042236431 | 7.792 | 1.565 / 58 | element 7, asphere |
| 15 | 38.47659351 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -4.733814 | -1.421581E-04 | -7.680498E-07 | 9.572342E-09 | -2.342519E-11 |
| 4 | -0.7650211 | -5.453844E-04 | -3.610947E-06 | -1.497933E-07 | -1.423417E-09 |
| 10 | -50 | -1.080047E-03 | 1.668178E-05 | -2.501339E-07 | 1.546893E-09 |
| 11 | -2.277705 | -5.124863E-04 | 1.770821E-05 | -2.872909E-07 | 2.181836E-09 |
| 14 | -0.4231148 | -6.608717E-05 | -2.428701E-06 | 3.857661E-08 | -1.423E-09 |
| 15 | 50 | 3.829046E-04 | -1.066181E-05 | -6.535817E-07 | 1.180745E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2583 | mm | 0.013 | printed | TABLE-US-00029 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.138 | mm | 0.145 | printed | TABLE-US-00029 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.116 | mm | 0.0889 | printed | TABLE-US-00029 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.226 | mm | 0.138 | printed | TABLE-US-00029 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.747 | mm | 0.102 | printed | TABLE-US-00029 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.616 | mm | 0.0769 | printed | TABLE-US-00029 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.447 | mm | 0.116 | printed | TABLE-US-00029 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.418 | mm | 0.131 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -9.69719): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 1% difference for
  high-dispersion material).
