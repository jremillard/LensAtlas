# Wide-angle lens, 3 elements, 0.967 mm, f/1.8

- lens: US10114194B2/embodiment-3
- source: US10114194B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.967
- f_number: 1.8
- half_field_deg: 45.85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 0.967 mm at f/1.8,
with a half field of 45.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.8483 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop |
| 2 | 1.149364832 | 0.483 | 1.545 / 55.99 | element 1, asphere |
| 3 | -0.567899584 | 0.139 | air | asphere |
| 4 | infinity | 0 | air |  |
| 5 | -0.209076778 | 0.177 | 1.643 / 22.47 | element 2, asphere |
| 6 | -0.383313533 | 0.023 | air | asphere |
| 7 | 0.617142404 | 0.476 | 1.545 / 55.99 | element 3, asphere |
| 8 | 1.833755718 | 0.163 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.13 |  |
| 10 | infinity | 0.095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.553083 | -4.647532E-01 | 3.794284E+00 | -3.909617E+02 | 9.477053E+03 | -4.120078E+04 | -1.331595E+06 | 1.191308E+07 |
| 3 | -0.429466 | 1.141386E+00 | -1.137661E+02 | 2.529425E+03 | -3.366505E+04 | 2.801816E+05 | -1.293165E+06 | 2.469069E+06 |
| 5 | -0.8619843 | 1.228677E+01 | -2.237222E+02 | 3.514219E+03 | -2.470105E+04 | 8.224834E+04 | -1.108675E+05 | 3.623981E+04 |
| 6 | -0.701704 | 2.927896E+00 | -4.018216E+01 | 4.122324E+02 | -1.239024E+03 | 5.154358E+02 | 5.973147E+02 | 5.545968E+03 |
| 7 | -7.542044 | 2.424297E-01 | -9.864433E+00 | 5.444734E+01 | -1.556839E+02 | 1.314751E+02 | 3.188239E+02 | -6.151683E+02 |
| 8 | 0.8137776 | 1.292947E+00 | -9.683351E+00 | 3.028484E+01 | -5.844136E+01 | 6.882955E+01 | -4.514124E+01 | 1.251737E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.966775 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.772 | mm | 0.00618 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.183 | mm | 0.00946 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.496 | mm | 0.012 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
