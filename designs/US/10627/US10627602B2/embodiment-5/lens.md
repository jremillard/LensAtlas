# Miniature camera lens, 6 elements, 3.32 mm, f/1.92

- lens: US10627602B2/embodiment-5
- source: US10627602B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.32
- f_number: 1.92
- half_field_deg: 43.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing apparatus and electronic device". It has 6 elements and 12 aspheric
surfaces. The focal length is 3.32 mm at f/1.92, with a half field of 43.6 degrees.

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
- Half field: 43.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.225 | 0.413 | 1.544 / 55.9 | element 1, asphere |
| 2 | 8.679 | 0.011 | air | asphere |
| 3 | infinity | 0.039 | air | stop |
| 4 | 2.994 | 0.24 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.035 | 0.319 | air | asphere |
| 6 | 22.218 | 0.645 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.628 | 0.209 | air | asphere |
| 8 | -0.973 | 0.315 | 1.639 / 23.3 | element 4, asphere |
| 9 | -1.19 | 0.05 | air | asphere |
| 10 | 11.883 | 0.722 | 1.544 / 55.9 | element 5, asphere |
| 11 | -5.205 | 0.05 | air | asphere |
| 12 | 3.356 | 0.916 | 1.671 / 19.5 | element 6, asphere |
| 13 | 1.526 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.6521 | -8.2197E-03 | 8.4548E-02 | -2.4841E-01 | 3.4131E-01 | -2.613E-01 | 4.9541E-02 | 0 |
| 2 | -82.696 | -1.3762E-01 | 6.2497E-01 | -1.747E+00 | 2.5993E+00 | -2.2792E+00 | 8.5656E-01 | 0 |
| 4 | -90 | 1.7273E-01 | -3.9632E-01 | 9.3582E-01 | -1.811E+00 | 1.7057E+00 | -6.3606E-01 | 0 |
| 5 | -6.083 | -7.8304E-02 | 1.9933E-01 | -3.4717E-01 | 2.4951E-01 | -6.1876E-02 | -6.3511E-03 | 0 |
| 6 | -90 | -9.896E-02 | -6.0467E-02 | 1.3624E-01 | -2.3275E-01 | 1.0687E-01 | 0 | 0 |
| 7 | 10.509 | -1.379E-01 | -2.549E-02 | -7.3255E-02 | 7.3116E-02 | -1.8483E-02 | 1.5074E-03 | 0 |
| 8 | -2.0039 | -5.0852E-02 | -2.7076E-01 | 1.2037E+00 | -2.1088E+00 | 1.8514E+00 | -7.8725E-01 | 1.2968E-01 |
| 9 | -3.0454 | 7.2905E-02 | -4.0765E-01 | 9.009E-01 | -9.2959E-01 | 4.9934E-01 | -1.3098E-01 | 1.3107E-02 |
| 10 | -11.964 | 1.9257E-01 | -3.0275E-01 | 2.5511E-01 | -1.4159E-01 | 4.4385E-02 | -6.9142E-03 | 4.1233E-04 |
| 11 | -1.4435 | 2.2879E-01 | -1.9422E-01 | 9.5086E-02 | -2.9043E-02 | 5.0162E-03 | -4.4696E-04 | 1.601E-05 |
| 12 | -4.1485 | -6.0647E-03 | -1.1746E-01 | 9.7398E-02 | -3.7501E-02 | 7.5179E-03 | -7.5271E-04 | 2.9479E-05 |
| 13 | -4.8861 | -5.3817E-02 | 6.0257E-03 | 2.8193E-03 | -1.2654E-03 | 2.0597E-04 | -1.5403E-05 | 4.3663E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.32 | mm | 0.0133 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 132.93 | mm | 1.06 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.11 | mm | 0.0569 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.4 | mm | 0.155 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.76 | mm | 0.0541 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -19.2377): strongly curved meniscus, printed -19.40 is
  0.8% off the value from the rounded data.
