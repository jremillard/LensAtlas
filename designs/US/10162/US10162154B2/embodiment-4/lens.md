# Wide-angle lens, 5 elements, 3.634 mm, f/1.9

- lens: US10162154B2/embodiment-4
- source: US10162154B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.634
- f_number: 1.9
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.634 mm at
f/1.9, with a half field of 47.5 degrees.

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
- Half field: 47.4996 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 2.4646678 | 0.538 | 1.515 / 56.55 | element 1, asphere |
| 3 | 12.86915025 | 0 | air | asphere |
| 4 | infinity | 0.261 | air |  |
| 5 | 6.755126656 | 0.209 | 1.642 / 22.46 | element 2, asphere |
| 6 | 2.891321047 | 0.139 | air | asphere |
| 7 | 7.178894173 | 0.398 | 1.545 / 55.96 | element 3, asphere |
| 8 | -12.92777333 | 0.562 | air | asphere |
| 9 | -2.969752208 | 0.613 | 1.545 / 55.96 | element 4, asphere |
| 10 | -0.900031851 | 0.1 | air | asphere |
| 11 | 2.875093291 | 0.516 | 1.545 / 55.96 | element 5, asphere |
| 12 | 0.8172137 | 0.699 | air | asphere |
| 13 | infinity | 0.42 | 1.517 / 64.13 |  |
| 14 | infinity | 0.693 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.50716 | 8.406016E-02 | -2.11193E-01 | 7.984912E-01 | -2.42267E+00 | 4.428146E+00 | -4.795584E+00 | 2.819646E+00 |
| 3 | 52.33785 | -1.360998E-01 | 3.590191E-01 | -1.589497E+00 | 3.784241E+00 | -5.550866E+00 | 4.887902E+00 | -2.383896E+00 |
| 5 | -89.99769 | -1.984541E-01 | 1.899798E-01 | -8.185793E-01 | 1.851635E+00 | -2.500364E+00 | 2.092999E+00 | -1.02698E+00 |
| 6 | -41.6556 | -4.129752E-02 | -1.087355E-03 | 4.790538E-02 | -3.45907E-01 | 7.634841E-01 | -7.825924E-01 | 3.798208E-01 |
| 7 | -13.87658 | -1.94607E-01 | 4.848715E-01 | -8.271808E-01 | 9.405804E-01 | -6.883561E-01 | 2.87657E-01 | -5.115591E-02 |
| 8 | -90 | -1.701503E-01 | 2.183325E-01 | -3.019675E-01 | 3.019432E-01 | -1.538327E-01 | -8.608696E-03 | 4.502694E-02 |
| 9 | 1.454453 | -1.398141E-01 | 1.437041E-01 | -1.943299E-01 | 1.686727E-01 | -4.524651E-02 | -1.657459E-02 | 1.259017E-02 |
| 10 | -1.961938 | 5.551032E-03 | -5.643249E-02 | 1.749267E-02 | -2.029441E-02 | 4.074131E-02 | -2.199426E-02 | 4.557034E-03 |
| 11 | -89.99959 | 4.662808E-02 | -8.786029E-02 | 5.843536E-02 | -2.260799E-02 | 5.158518E-03 | -6.796961E-04 | 4.797133E-05 |
| 12 | -4.732031 | -4.003649E-02 | 9.095735E-03 | -1.468344E-03 | 1.590155E-04 | -3.378284E-05 | 6.754536E-06 | -6.405964E-07 |

| surface | A18 |
|---|---|
| 2 | -7.039639E-01 |
| 3 | 4.92811E-01 |
| 5 | 2.270717E-01 |
| 6 | -7.092157E-02 |
| 7 | 5.512476E-04 |
| 8 | -1.274937E-02 |
| 9 | -2.202555E-03 |
| 10 | -3.186905E-04 |
| 11 | -1.4087E-06 |
| 12 | 2.193175E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6341 | mm | 0.0145 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.803 | mm | 0.0464 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.975 | mm | 0.0638 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.509 | mm | 0.0681 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.14 | mm | 0.0171 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.293 | mm | 0.0183 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -8.04383): printed focal lengths are computed at the
  555 nm reference wavelength; the V=22.46 index is a d-line value.
