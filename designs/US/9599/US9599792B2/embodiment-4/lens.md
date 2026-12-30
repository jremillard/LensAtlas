# Wide-angle lens, 6 elements, 3.218 mm, f/2.4

- lens: US9599792B2/embodiment-4
- source: US9599792B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.218
- f_number: 2.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.218 mm at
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
| 1 | infinity | -0.1153 | air | stop |
| 2 | 1.9738 | 0.3579 | 1.565 / 58 | element 1, asphere |
| 3 | 4.7567 | 0.3462 | air | asphere |
| 4 | -13.6369 | 0.4088 | 1.565 / 58 | element 2, asphere |
| 5 | -3.8601 | 0.1467 | air | asphere |
| 6 | -63.4776 | 0.2805 | 1.65 / 21.4 | element 3, asphere |
| 7 | -32.1708 | 0.1825 | air | asphere |
| 8 | -1.5674 | 0.7133 | 1.565 / 58 | element 4, asphere |
| 9 | -1.877 | 0.05 | air | asphere |
| 10 | -46.0136 | 0.8931 | 1.565 / 58 | element 5, asphere |
| 11 | -0.8905 | 0.05 | air | asphere |
| 12 | 9.5503 | 0.4772 | 1.583 / 30.2 | element 6, asphere |
| 13 | 0.6935 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.870853 | 9.19791E-02 | -3.98488E-02 | -6.29274E-03 | -3.49133E-02 | 0 | 0 |
| 3 | -20.74361 | 6.6072E-03 | -8.37284E-02 | 8.26826E-02 | -1.74154E-01 | 0 | 0 |
| 4 | 50 | -6.79937E-02 | -8.89973E-02 | 5.29845E-02 | -1.12239E-01 | 0 | 0 |
| 5 | 7.452931 | -1.32768E-01 | 5.32721E-02 | -1.0768E-01 | 4.28915E-02 | 0 | 0 |
| 6 | 50 | -2.22686E-01 | -8.4405E-03 | -8.88121E-02 | -1.70382E-03 | 0 | 0 |
| 7 | 50 | -6.16003E-02 | -2.64727E-02 | -8.50593E-03 | 1.1632E-02 | 0 | 0 |
| 8 | -2.602814 | 4.46219E-02 | 4.16821E-03 | 3.30289E-04 | -7.87274E-04 | 0 | 0 |
| 9 | -1.542815 | -4.1489E-02 | 6.62048E-03 | -1.12298E-03 | -1.94574E-04 | 0 | 0 |
| 10 | 50 | -3.5443E-02 | 1.62186E-02 | -3.60123E-03 | -9.70983E-04 | 2.32477E-05 | 5.99279E-05 |
| 11 | -5.580298 | -8.67806E-03 | -4.61339E-03 | 1.28808E-04 | 9.25381E-05 | 4.16668E-05 | -4.47434E-06 |
| 12 | -47.087275 | -5.23503E-02 | -5.03832E-03 | -6.55594E-03 | 2.70248E-03 | 6.90199E-05 | -8.55074E-05 |
| 13 | -4.805424 | -3.10136E-02 | 2.86219E-03 | -1.05944E-04 | -1.01905E-05 | 6.94176E-07 | -3.12665E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2179 | mm | 0.0129 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.7063 | mm | 0.0457 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.3878 | mm | 0.0751 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 99.9991 | mm | 0.8 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -100.001 | mm | 0.8 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.5957 | mm | 0.0128 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.3086 | mm | 0.0105 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 10, 11
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
