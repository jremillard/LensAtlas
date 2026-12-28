# Wide-angle lens, 4 elements, 1.82 mm, f/2

- lens: US8432622B2/embodiment-7
- source: US8432622B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.82
- f_number: 2
- half_field_deg: 48.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.82 mm at f/2, with a half field of
48.6 degrees.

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
- Half field: 48.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40 | 1 | 1.523 / 51.5 | element 1, asphere |
| 2 | 1.86999 | 0.282 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | -20 | 0.876 | 1.535 / 56.3 | element 2, asphere |
| 5 | -0.75028 | 0.15 | air | asphere |
| 6 | -3.6972 | 0.4 | 1.614 / 25.6 | element 3, asphere |
| 7 | 1.93553 | 0.206 | air | asphere |
| 8 | -11.0284 | 1.2 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.05961 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 6.87193E-02 | -2.06158E-02 | 5.54629E-03 | 1.01782E-04 | 0 |
| 2 | -10.9253 | 5.58833E-01 | -9.57665E-02 | -1.84398E+00 | 7.81177E+00 | 0 |
| 4 | 3 | -9.65654E-02 | 8.67531E-02 | 2.32766E-01 | -1.63577E-01 | 0 |
| 5 | -1.82476 | -9.96848E-02 | 4.34267E-02 | -2.76853E-01 | 2.53834E-01 | 0 |
| 6 | 5.87987 | -5.59726E-02 | 5.95005E-02 | 1.57063E-02 | 7.38146E-04 | -6.82394E-03 |
| 7 | -15.6701 | -1.93859E-02 | 1.4602E-02 | -1.46441E-02 | -3.83996E-03 | 1.01789E-03 |
| 8 | -1.26325 | 1.18729E-01 | -3.63034E-02 | -3.88525E-03 | 1.74072E-03 | -9.60298E-04 |
| 9 | -0.706256 | 6.67775E-02 | -1.88968E-02 | 2.06241E-02 | -1.37753E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.78 | mm | 0.0302 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.01 | mm | 0.0161 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
