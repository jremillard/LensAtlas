# Miniature camera lens, 5 elements, 2.37 mm, f/2.155

- lens: US10088652B2/table-11
- source: US10088652B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.37
- f_number: 2.155
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens and imaging
apparatus including the same". It has 5 elements and 9 aspheric surfaces. The focal length is 2.37
mm at f/2.15, with a half field of 42.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 800 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.637 | 0.19 | 1.547 / 56 | element 1, asphere |
| 2 | 1.124 | 0.039 | air | asphere |
| 3 | 1.124 | 0.452 | 1.547 / 56 | element 2, stop, asphere |
| 4 | -2.618 | 0.028 | air | asphere |
| 5 | 10.356 | 0.19 | 1.658 / 21.5 | element 3 |
| 6 | 2.232 | 0.447 | air | asphere |
| 7 | -1.33 | 0.58 | 1.547 / 56 | element 4, asphere |
| 8 | -0.729 | 0.029 | air | asphere |
| 9 | 2.165 | 0.537 | 1.538 / 56 | element 5, asphere |
| 10 | 0.736 | 0.313 | air | asphere |
| 11 | infinity | 0.11 | 1.519 / 64.2 |  |
| 12 | infinity | 0.517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -13.68 | -2.435E-02 | 1.34E-01 | -1.029E+00 | 1.353E+00 | -1.775E-01 | -9.241E-01 | -8.149E-01 |
| 2 | -10.44 | -4.531E-01 | 8.362E-01 | -5.434E-01 | 1.506E+00 | -1.019E+01 | 9.338E+00 | -3.561E+00 |
| 3 | -10.95 | -1.491E-01 | 2.231E-02 | 9.055E-01 | 7.624E-01 | -1.508E+01 | 1.381E+01 | -6.427E+00 |
| 4 | -49.69 | -4.837E-01 | 8.958E-01 | -3.283E+00 | 1.064E+01 | -2.483E+01 | 2.358E+01 | -9.257E+00 |
| 6 | -3.545 | 1.911E-01 | -2.681E-01 | 4.608E-02 | 6.721E-01 | 4.43E-01 | -2.708E+00 | 1.995E+00 |
| 7 | 1.678 | 1.023E-01 | -4.191E-01 | 4.541E-01 | -3.974E-01 | 5.95E-01 | -6.053E-01 | -2.036E-01 |
| 8 | -0.4854 | 3.523E-01 | -4.394E-01 | 5.649E-01 | -1.803E-01 | -1.067E-01 | 7.227E-02 | 8.195E-02 |
| 9 | -0.1182 | -4.438E-01 | 3.672E-01 | -2.037E-01 | 8.109E-02 | -2.211E-02 | 3.339E-03 | -1.242E-04 |
| 10 | -4.476 | -1.804E-01 | 1.325E-01 | -7.006E-02 | 2.305E-02 | -4.406E-03 | 4.388E-04 | -2.905E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.007E-01 | -1.618E-02 |
| 2 | -1.543E-01 | 0 |
| 3 | -1.114E-01 | 0 |
| 4 | 1.151E-01 | 0 |
| 6 | 1.826E-02 | 0 |
| 7 | -4.602E-02 | 1.726E+00 |
| 8 | 7.719E-02 | 8.444E-02 |
| 9 | -1.432E-05 | -1.046E-06 |
| 10 | 3.689E-06 | -2.661E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.37 | mm | 0.00948 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.54 | mm | 0.0603 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
