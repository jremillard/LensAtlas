# Miniature camera lens, 4 elements, 1.997 mm, f/2

- lens: US9817211B2/embodiment-4
- source: US9817211B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.997
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens system with a
wide field of view". It has 4 elements and 8 aspheric surfaces. The focal length is 1.997 mm at f/2,
with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 0 | air | stop |
| 3 | 1.888 | 0.594 | 1.544 / 56 | element 1, asphere |
| 4 | -1.549 | 0.259 | air | asphere |
| 5 | -0.647 | 0.226 | 1.634 / 23.9 | element 2, asphere |
| 6 | -1.256 | 0.03 | air | asphere |
| 7 | -3.226 | 0.567 | 1.544 / 56 | element 3, asphere |
| 8 | -0.533 | 0.028 | air | asphere |
| 9 | 1.911 | 0.3 | 1.535 / 56 | element 4, asphere |
| 10 | 0.473 | 0.405 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.167 |  |
| 12 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -3.3383 | -1.4388E-01 | -1.2716E-01 | -2.9005E+00 | 7.8056E+00 | -8.4782E+00 | -2.5473E+01 |
| 4 | 3.0263 | -3.1605E-01 | -6.456E-02 | 1.5285E+00 | -5.6547E+00 | 8.8967E+00 | -5.9186E+00 |
| 5 | -1.7821 | -1.7894E-01 | 1.7896E-01 | 8.4931E+00 | -3.498E+01 | 5.8353E+01 | -3.5383E+01 |
| 6 | -2.4069 | 4.6278E-01 | -7.2142E-01 | 2.5777E+00 | -4.4221E+00 | 1.8147E+00 | 1.0531E+00 |
| 7 | 9.8876 | 2.5947E-01 | -3.1865E-01 | -2.4708E+00 | 1.0012E+01 | -1.4065E+01 | 7.3561E+00 |
| 8 | -2.835 | 1.8403E-01 | -1.2572E+00 | 3.1096E+00 | -5.569E+00 | 6.3269E+00 | -2.6318E+00 |
| 9 | -140.03 | 1.9241E-01 | -1.3327E+00 | 2.2686E+00 | -2.1912E+00 | 1.2177E+00 | -3.1494E-01 |
| 10 | -5.7255 | -1.6798E-01 | 1.3981E-02 | 6.7103E-02 | -7.161E-02 | 3.0848E-02 | -5.55E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.997 | mm | 0.00799 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.659 | mm | 0.0133 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.435 | mm | 0.0195 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.088 | mm | 0.0087 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.262 | mm | 0.0101 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -2.45871): the printed focal length is evidently
  computed at a green reference wavelength (555 nm) while the table's indices are d-line values;
  shifting n of this high-dispersion lens reproduces it.
