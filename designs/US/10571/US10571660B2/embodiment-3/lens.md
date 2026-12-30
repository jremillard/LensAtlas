# Wide-angle lens, 5 elements, 2.09 mm, f/2.25

- lens: US10571660B2/embodiment-3
- source: US10571660B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.09
- f_number: 2.25
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
2.09 mm at f/2.25, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.012 | air | stop |
| 2 | 2.009 | 0.33 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.407 | 0.002 | air | asphere |
| 4 | infinity | 0.176 | air |  |
| 5 | -2.992 | 0.565 | 1.544 / 55.9 | element 2, asphere |
| 6 | -1.183 | 0.155 | air | asphere |
| 7 | -0.475 | 0.302 | 1.66 / 20.4 | element 3, asphere |
| 8 | -0.571 | 0.03 | air | asphere |
| 9 | 1.594 | 0.3 | 1.66 / 20.4 | element 4, asphere |
| 10 | 0.551 | 0.034 | air | asphere |
| 11 | 0.562 | 0.5 | 1.544 / 55.9 | element 5, asphere |
| 12 | 1.299 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.85017 | -1.5778E-01 | -7.1393E-01 | 2.4351E+00 | -1.1072E+01 | 0 | 0 | 0 |
| 3 | -67.961 | -4.3776E-01 | -9.6072E-01 | 9.8665E-02 | -2.9407E+00 | 0 | 0 | 0 |
| 5 | -77.49 | -8.5737E-01 | 9.3357E-02 | 5.5133E-01 | -2.5748E+01 | 5.8337E+01 | -3.2228E+01 | 0 |
| 6 | -19.667 | -1.5214E+00 | 2.1848E+00 | -1.6514E+00 | -7.3809E-01 | 1.5877E+00 | -5.1284E-01 | 0 |
| 7 | -1.9727 | -1.0923E+00 | 2.4193E+00 | -1.6779E+00 | 1.6013E+00 | -1.8571E+00 | 8.5569E-01 | -1.2251E-01 |
| 8 | -2.7726 | -7.2731E-01 | 1.5257E+00 | -1.8504E+00 | 1.7061E+00 | -5.5031E-01 | 0 | 0 |
| 9 | -1 | -2.192E-01 | -2.7033E-01 | 3.9291E-01 | -1.9076E-01 | 1.782E-02 | 1.2101E-02 | -2.662E-03 |
| 10 | -5.2535 | -1.3316E-01 | -1.1803E-01 | 2.255E-01 | -1.5062E-01 | 5.192E-02 | -9.0997E-03 | 6.2899E-04 |
| 11 | -4.8179 | -1.8894E-01 | 1.1186E-01 | -6.6405E-02 | 3.1729E-02 | -8.7741E-03 | 1.238E-03 | -6.9806E-05 |
| 12 | -8.1416 | -6.3544E-03 | -2.686E-02 | 7.0059E-03 | 9.5399E-04 | -9.9659E-04 | 2.1521E-04 | -1.49E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.09 | mm | 0.00836 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.93 | mm | 0.135 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.44 | mm | 0.0115 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.47 | mm | 0.0118 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14, A16 of surfaces 6, 7, 8, 9
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 17.0714): thick steep meniscus of weak power; the
  printed f3 (1-2% off) is within its sensitivity to the rounded radii and index.
