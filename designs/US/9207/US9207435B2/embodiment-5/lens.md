# Miniature camera lens, 5 elements, 2.59 mm, f/2.6

- lens: US9207435B2/embodiment-5
- source: US9207435B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.59
- f_number: 2.6
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
2.59 mm at f/2.6, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.144 | 0.356 | 1.535 / 55.7 | element 1, asphere |
| 2 | -20.185 | 0.01 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | -11.373 | 0.182 | 1.65 / 21.4 | element 2, asphere |
| 5 | 5.482 | 0.304 | air | asphere |
| 6 | 9.494 | 0.229 | 1.632 / 23.4 | element 3, asphere |
| 7 | 13.582 | 0.348 | air | asphere |
| 8 | -11.955 | 0.313 | 1.65 / 21.4 | element 4, asphere |
| 9 | 12.67 | 0.07 | air | asphere |
| 10 | 1.136 | 0.626 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.961 | 0.3 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1784 | -6.5246E-02 | 2.3462E-01 | -2.3789E+00 | 6.5919E+00 | -9.5708E+00 | 2.3255E+00 | 0 |
| 2 | -1 | -1.7686E-01 | -1.2539E-01 | 6.0328E+00 | -3.0979E+01 | 5.4433E+01 | -2.4238E+01 | 0 |
| 4 | -26.095 | -1.5792E-01 | 6.6867E-01 | 3.6742E+00 | -3.0436E+01 | 6.5309E+01 | -2.6534E+01 | 0 |
| 5 | -29.962 | -1.1491E-01 | 4.0119E-01 | -1.05E+00 | -2.4418E+00 | 5.5013E-03 | 9.4131E+00 | 0 |
| 6 | 3.4972 | -4.6839E-01 | -5.1654E-01 | -2.7106E+00 | 3.4931E+01 | -1.6471E+02 | 3.1777E+02 | -2.2422E+02 |
| 7 | -29.633 | -3.2948E-01 | -9.7686E-02 | -5.337E+00 | 3.2349E+01 | -8.5117E+01 | 1.0488E+02 | -4.4499E+01 |
| 8 | 3.3974 | 7.5347E-01 | -2.8708E+00 | 5.0689E+00 | -6.6029E+00 | 4.774E+00 | -1.8942E+00 | 5.3768E-01 |
| 9 | -1 | 2.9253E-01 | -7.899E-01 | 8.1057E-01 | -6.4099E-01 | 3.8498E-01 | -1.3263E-01 | 1.8376E-02 |
| 10 | -1.4665 | -8.9979E-01 | 9.6687E-01 | -6.4906E-01 | 2.8481E-01 | -7.7726E-02 | 1.1889E-02 | -7.782E-04 |
| 11 | -3.3207 | -3.957E-01 | 4.1633E-01 | -3.5025E-01 | 1.9217E-01 | -6.2639E-02 | 1.0799E-02 | -7.5355E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.59 | mm | 0.0104 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.67 | mm | 0.0454 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 48.85 | mm | 0.391 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.42 | mm | 0.0754 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 48.28 | mm | 0.386 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 47.2543): weak element, printed radii too coarse
  (47.25 from the table against printed 48.28).
