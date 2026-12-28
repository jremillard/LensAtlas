# Miniature camera lens, 7 elements, 4.572 mm, f/2

- lens: US9348113B2/table-6
- source: US9348113B2
- example: Table 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.572
- f_number: 2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.572 mm at
f/2, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.33354 | air | stop |
| 2 | 2.15728 | 0.600257 | 1.565 / 58 | element 1, asphere |
| 3 | 7.95102 | 0.580328 | air | asphere |
| 4 | -4.57617 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 26.12977 | 0.096215 | air | asphere |
| 6 | 6.53034 | 0.536917 | 1.565 / 58 | element 3, asphere |
| 7 | -23.5826 | 0.170061 | air | asphere |
| 8 | 2.58441 | 0.302053 | 1.65 / 21.4 | element 4, asphere |
| 9 | 2.9022 | 0.695806 | air | asphere |
| 10 | 17.31457 | 0.552455 | 1.584 / 40.5 | element 5, asphere |
| 11 | -2.57945 | 0.526363 | air | asphere |
| 12 | -2.38582 | 0.354906 | 1.65 / 21.4 | element 6, asphere |
| 13 | -4.47565 | 0.200051 | air | asphere |
| 14 | -3.19504 | 0.352119 | 1.565 / 58 | element 7, asphere |
| 15 | 7.98292 | 0.3 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.135729 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.04929 | 3.99752E-03 | -3.43914E-05 | 3.06709E-03 | -1.92345E-03 | 0 | 0 |
| 3 | 18.763452 | -2.65753E-03 | -5.82241E-03 | 3.81493E-03 | -3.58015E-03 | 0 | 0 |
| 4 | -3.146052 | -5.38259E-04 | -3.27978E-03 | 2.08987E-03 | -1.95683E-03 | 0 | 0 |
| 5 | 50 | 4.2648E-04 | 7.15484E-03 | -1.24014E-03 | 1.58148E-03 | 0 | 0 |
| 6 | 11.511117 | -1.12976E-02 | -1.05403E-02 | -1.67228E-03 | 5.97801E-04 | 0 | 0 |
| 7 | -50 | -5.06681E-03 | -8.71238E-03 | -1.30073E-03 | -1.51067E-04 | 0 | 0 |
| 8 | -8.387968 | -4.77471E-03 | -1.13776E-03 | -3.79868E-05 | -5.94383E-05 | 0 | 0 |
| 9 | -10.084497 | -9.45197E-03 | -2.5239E-04 | -6.25262E-05 | -3.28088E-05 | 0 | 0 |
| 10 | -21.814536 | -1.89927E-02 | 1.40796E-03 | -6.62896E-04 | -5.77386E-05 | -4.45309E-06 | -2.11574E-06 |
| 11 | -1.977364 | 2.12693E-03 | 8.09418E-04 | 1.73159E-04 | 6.40561E-06 | -1.80035E-06 | -6.35294E-07 |
| 12 | -0.189956 | 1.37038E-02 | -1.0134E-03 | 8.89894E-05 | 4.68212E-05 | 4.24385E-06 | -6.87562E-07 |
| 13 | -0.012338 | 3.06638E-03 | -5.02083E-04 | -4.41194E-05 | -9.4804E-07 | 3.32117E-07 | 7.72687E-08 |
| 14 | -0.236608 | 2.49475E-03 | 4.46483E-04 | 2.61112E-05 | 1.3921E-06 | 2.96859E-08 | -9.92819E-09 |
| 15 | -49.681093 | -4.17639E-03 | -8.87102E-04 | 3.25266E-05 | -4.51219E-08 | -2.85078E-08 | 6.5101E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5724 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.051 | mm | 0.0404 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.067 | mm | 0.0485 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.11 | mm | 0.0729 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 26.419 | mm | 0.211 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.881 | mm | 0.031 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.424 | mm | 0.0674 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.993 | mm | 0.0319 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
