# Wide-angle lens, 5 elements, 1.309 mm, f/2.3

- lens: US12366728B2/embodiment-1
- source: US12366728B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.309
- f_number: 2.3
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, image
acquisition module and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.309 mm at f/2.3, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.501 | 0.3 | 1.535 / 55.751 | element 1, asphere |
| 2 | 0.784 | 0.374 | air | asphere |
| 3 | 1.077 | 0.623 | 1.661 / 20.37 | element 2, asphere |
| 4 | 2.146 | 0.22 | air | asphere |
| 5 | infinity | 0.102 | air | stop in the patent, stop |
| 6 | 2.988 | 0.831 | 1.535 / 55.751 | 5 in the patent, element 3, asphere |
| 7 | -1.063 | 0.05 | air | 6 in the patent, asphere |
| 8 | -2.916 | 0.287 | 1.661 / 20.37 | 7 in the patent, element 4, asphere |
| 9 | 25.946 | 0.27 | air | 8 in the patent, asphere |
| 10 | 1.047 | 0.964 | 1.535 / 55.751 | 9 in the patent, element 5, asphere |
| 11 | 2.571 | 0.29 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.517 / 64.167 | 11 in the patent |
| 13 | infinity | 0.344 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99 | 9.937E-02 | -6.255E-02 | -1.709E-02 | 6.592E-02 | -5.478E-02 | 2.435E-02 | -6.297E-03 |
| 2 | -1.438 | 2.474E-01 | -1.267E+00 | 8.362E+00 | -3.402E+01 | 7.942E+01 | -1.119E+02 | 9.579E+01 |
| 3 | -0.1577 | -8.695E-02 | -3.478E-01 | 4.259E+00 | -2.588E+01 | 8.687E+01 | -1.71E+02 | 2.015E+02 |
| 4 | 1.887 | 2.111E-01 | 1.54E+00 | -3.249E+01 | 4.49E+02 | -3.552E+03 | 1.746E+04 | -5.218E+04 |
| 6 | 7.901 | -6.801E-02 | 7.344E-01 | -1.435E+01 | 1.289E+02 | -7.162E+02 | 2.486E+03 | -5.276E+03 |
| 7 | 0.4454 | 6.444E-01 | -1.221E+01 | 8.469E+01 | -3.618E+02 | 1.012E+03 | -1.878E+03 | 2.242E+03 |
| 8 | -86.9 | 3.021E-01 | -1.071E+01 | 6.881E+01 | -2.675E+02 | 6.751E+02 | -1.122E+03 | 1.182E+03 |
| 9 | -99 | -1.872E-01 | -1.639E+00 | 9.201E+00 | -2.613E+01 | 4.677E+01 | -5.492E+01 | 4.123E+01 |
| 10 | -5.005 | -1.131E-01 | 1.04E-01 | -5.969E-01 | 1.73E+00 | -2.734E+00 | 2.552E+00 | -1.41E+00 |
| 11 | -0.569 | -2.744E-02 | -1.155E-01 | 6.248E-02 | 5.955E-02 | -1.091E-01 | 7.303E-02 | -2.574E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 8.941E-04 | -5.389E-05 |
| 2 | -4.604E+01 | 9.538E+00 |
| 3 | -1.322E+02 | 3.705E+01 |
| 4 | 8.66E+04 | -6.111E+04 |
| 6 | 6.283E+03 | -3.218E+03 |
| 7 | -1.569E+03 | 4.903E+02 |
| 8 | -7.062E+02 | 1.806E+02 |
| 9 | -1.793E+01 | 3.435E+00 |
| 10 | 4.265E-01 | -5.448E-02 |
| 11 | 4.711E-03 | -3.525E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.309 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.656 | mm | 0.0212 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.579 | mm | 0.0126 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.952 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.706 | mm | 0.0216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
