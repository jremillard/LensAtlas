# Wide-angle lens, 5 elements, 1.96 mm, f/2.32

- lens: US10209488B2/embodiment-10
- source: US10209488B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.96
- f_number: 2.32
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.96 mm at f/2.32, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.542 | 0.25 | 1.566 / 37.4 | element 1, asphere |
| 2 | -1.611 | 1.013 | air | asphere |
| 3 | infinity | 0.002 | air | stop |
| 4 | 3.651 | 0.746 | 1.544 / 56 | element 2, asphere |
| 5 | -1.218 | 0.025 | air | asphere |
| 6 | 2.618 | 0.2 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.203 | 0.482 | air | asphere |
| 8 | -1.85 | 0.686 | 1.544 / 56 | element 4, asphere |
| 9 | -0.636 | 0.03 | air | asphere |
| 10 | 2.29 | 0.447 | 1.614 / 26 | element 5, asphere |
| 11 | 0.635 | 0.5 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.114 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.8912 | 2.4892E-01 | -1.5343E-01 | 9.753E-02 | -4.0714E-02 | 9.7687E-03 | -9.8186E-04 | 0 |
| 2 | 0.10514 | 2.8431E-01 | -1.3881E-01 | 9.1184E-02 | -2.4323E-02 | -7.6164E-04 | 2.1336E-03 | 0 |
| 4 | -63.789 | 1.0697E-01 | -3.4636E-01 | -2.7019E-01 | 7.6772E-01 | -1.0646E+00 | 0 | 0 |
| 5 | -0.53553 | 1.1187E-02 | 3.9085E-01 | -1.4552E+00 | 4.708E-01 | 5.1877E-01 | 0 | 0 |
| 6 | -4.3542 | -5.0745E-01 | 1.2614E+00 | -2.5723E+00 | 2.695E+00 | -1.7863E+00 | 6.6915E-01 | 0 |
| 7 | -1.7527 | -5.1519E-01 | 1.1072E+00 | -1.6913E+00 | 1.5326E+00 | -7.0712E-01 | 1.2248E-01 | 0 |
| 8 | -0.44852 | 1.825E-01 | -3.183E-02 | 1.48E-01 | -2.2332E-01 | 1.2539E-01 | -2.8488E-02 | 1.8139E-03 |
| 9 | -1.7954 | 2.5252E-01 | -6.043E-01 | 9.1624E-01 | -5.8132E-01 | 1.5246E-01 | -8.054E-03 | -1.8544E-03 |
| 10 | -90 | -3.0886E-02 | -3.4183E-01 | 5.5624E-01 | -4.7374E-01 | 2.2415E-01 | -5.3897E-02 | 5.0951E-03 |
| 11 | -5.589 | -1.3847E-01 | 9.0032E-02 | -4.1461E-02 | 1.2215E-02 | -2.2357E-03 | 2.2888E-04 | -1.0012E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.96 | mm | 0.00784 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 201.96 | mm | 1.62 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.69 | mm | 0.0295 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.6 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 205.5): element 1 is nearly afocal, so the printed
  201.96 (calc 205.5) is within what rounding of the radii and index gives.
