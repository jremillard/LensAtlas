# Wide-angle lens, 6 elements, 3.215 mm, f/2.4

- lens: US9599793B2/embodiment-4
- source: US9599793B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.215
- f_number: 2.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.215 mm at
f/2.4, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1076 | air | stop |
| 2 | 2.11738 | 0.266827 | 1.565 / 58 | element 1, asphere |
| 3 | 5.3512 | 0.632352 | air | asphere |
| 4 | -70.376 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 8.30937 | 0.05 | air | asphere |
| 6 | 7.33317 | 0.704856 | 1.565 / 58 | element 3, asphere |
| 7 | 6.2655 | 0.179753 | air | asphere |
| 8 | -71.3253 | 0.832052 | 1.565 / 58 | element 4, asphere |
| 9 | -3.00366 | 0.05 | air | asphere |
| 10 | 3.39743 | 0.688338 | 1.583 / 30.2 | element 5, asphere |
| 11 | -0.88643 | 0.05 | air | asphere |
| 12 | -3.71543 | 0.341582 | 1.65 / 21.4 | element 6, asphere |
| 13 | 0.86762 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.390114 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.486403 | 2.04365E-02 | -2.2314E-04 | -1.38724E-02 | -3.43174E-02 | 0 | 0 |
| 3 | 20.037896 | -2.64263E-02 | -4.14775E-02 | 2.90103E-02 | -9.51296E-02 | 0 | 0 |
| 4 | -47.836825 | -6.23748E-02 | -8.13771E-02 | 4.58996E-02 | -5.48557E-02 | 0 | 0 |
| 5 | -29.024308 | -4.89634E-02 | -1.98137E-02 | 3.31295E-03 | 5.63444E-03 | 0 | 0 |
| 6 | -50 | -7.36367E-02 | 1.49424E-02 | 6.2523E-03 | -2.22654E-03 | 0 | 0 |
| 7 | -50 | -5.44326E-02 | 1.26389E-04 | -9.65532E-03 | 1.31869E-03 | 0 | 0 |
| 8 | -50 | 3.1055E-02 | -1.53251E-02 | -6.4436E-04 | 4.32109E-04 | 1.12574E-05 | -1.67195E-05 |
| 9 | 0.852 | -6.78629E-03 | 6.69398E-03 | 8.22081E-04 | -2.79839E-04 | 0 | 0 |
| 10 | -50 | -9.52025E-02 | -5.50756E-05 | 1.93277E-03 | 3.34627E-04 | -2.83487E-06 | -2.29381E-06 |
| 11 | -4.524978 | -4.66619E-02 | 3.84923E-03 | 1.04105E-03 | 4.71334E-06 | 0 | 0 |
| 12 | -50 | 5.85686E-03 | 2.44221E-03 | -2.20103E-03 | -1.06522E-04 | 1.22764E-04 | -1.18112E-05 |
| 13 | -4.286435 | -2.63594E-02 | 3.69409E-03 | -1.35587E-04 | -5.32157E-05 | 6.83844E-06 | -2.53079E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2152 | mm | 0.0129 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.0219 | mm | 0.0482 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.4204 | mm | 0.0914 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -99.9997 | mm | 0.8 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.5256 | mm | 0.0442 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.2817 | mm | 0.0103 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.0512 | mm | 0.00841 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 9, 10, 12,
  13 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
