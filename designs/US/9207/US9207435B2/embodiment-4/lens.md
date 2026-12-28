# Miniature camera lens, 5 elements, 2.33 mm, f/1.9

- lens: US9207435B2/embodiment-4
- source: US9207435B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.33
- f_number: 1.9
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
2.33 mm at f/1.9, with a half field of 42.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.135 | 0.392 | 1.565 / 56.5 | element 1, asphere |
| 3 | 5.516 | 0.057 | air | asphere |
| 4 | -10.835 | 0.18 | 1.65 / 21.4 | element 2, asphere |
| 5 | 39.061 | 0.218 | air | asphere |
| 6 | 9.257 | 0.211 | 1.65 / 21.4 | element 3, asphere |
| 7 | 13.582 | 0.292 | air | asphere |
| 8 | -45.822 | 0.326 | 1.65 / 21.4 | element 4, asphere |
| 9 | 12.67 | 0.07 | air | asphere |
| 10 | 1.026 | 0.557 | 1.565 / 56 | element 5, asphere |
| 11 | 0.933 | 0.3 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19052 | -7.8312E-02 | 3.8174E-01 | -2.5697E+00 | 5.6527E+00 | -7.9286E+00 | 2.3256E+00 | 0 |
| 3 | -1 | -2.397E-01 | -1.2608E+00 | 7.2832E+00 | -2.3597E+01 | 3.9222E+01 | -2.4238E+01 | 0 |
| 4 | 4.05 | -2.1685E-01 | 1.5719E-01 | 4.6612E+00 | -1.9856E+01 | 3.9226E+01 | -2.6534E+01 | 0 |
| 5 | -19.12 | -6.8367E-02 | 6.8334E-01 | 8.9534E-03 | -4.6163E-01 | -6.475E+00 | 9.4131E+00 | 0 |
| 6 | -30 | -4.9648E-01 | -3.5596E-01 | -1.9174E+00 | 3.4978E+01 | -1.6387E+02 | 3.1777E+02 | -2.2422E+02 |
| 7 | -29.043 | -3.6946E-01 | -1.0736E-01 | -5.1828E+00 | 3.2629E+01 | -8.5187E+01 | 1.0437E+02 | -4.4753E+01 |
| 8 | -30 | 8.0338E-01 | -2.9468E+00 | 5.132E+00 | -6.5488E+00 | 4.781E+00 | -1.93E+00 | 4.8529E-01 |
| 9 | -1 | 3.349E-01 | -7.8972E-01 | 8.0126E-01 | -6.4266E-01 | 3.85E-01 | -1.325E-01 | 1.8445E-02 |
| 10 | -1.5605 | -8.9129E-01 | 9.6397E-01 | -6.4921E-01 | 2.849E-01 | -7.7689E-02 | 1.1893E-02 | -7.7957E-04 |
| 11 | -3.4293 | -3.8997E-01 | 4.1235E-01 | -3.4925E-01 | 1.9235E-01 | -6.2592E-02 | 1.0797E-02 | -7.5535E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.33 | mm | 0.00932 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.04 | mm | 0.104 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.9 | mm | 0.351 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.24 | mm | 0.122 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.64 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
