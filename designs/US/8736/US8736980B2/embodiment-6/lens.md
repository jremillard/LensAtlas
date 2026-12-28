# Wide-angle lens, 5 elements, 1.35 mm, f/2.6

- lens: US8736980B2/embodiment-6
- source: US8736980B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.35
- f_number: 2.6
- half_field_deg: 52.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 1.35 mm at f/2.6, with a half field of 52.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.452 | 0.877 | 1.535 / 56.3 | element 1, asphere |
| 2 | 5.566 | 0.225 | air | asphere |
| 3 | -1.89 | 0.257 | 1.535 / 56.3 | element 2, asphere |
| 4 | -1.277 | -0.031 | air | asphere |
| 5 | infinity | 0.135 | air | stop |
| 6 | 1.735 | 0.927 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.598 | 0.144 | air | asphere |
| 8 | -0.283 | 0.23 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.978 | 0.045 | air | asphere |
| 10 | 0.46 | 0.44 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.009 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -18.581 | 1.46E-01 | -5.591E-02 | 9.8809E-03 | 1.0668E-02 | -6.9053E-03 | 1.4013E-03 | 0 |
| 2 | 2 | 5.9395E-01 | 5.3776E-01 | -1.4669E+00 | 2.98E+00 | 1.0619E+01 | 5.8877E+00 | 0 |
| 3 | -4.1157 | -2.5729E-01 | -2.44E+00 | 9.9117E+00 | -3.6134E+01 | 3.5927E+01 | 9.4526E-07 | 0 |
| 4 | -2.3802 | -8.1378E-01 | -1.6305E+00 | 2.6246E+01 | -1.1054E+02 | 3.7781E+01 | 3.9798E-08 | 0 |
| 6 | -2.1443 | -4.5108E-01 | 3.5763E+00 | -3.5488E+01 | 2.0513E+02 | -6.365E+02 | 8.1414E+02 | 0 |
| 7 | -6.3568 | -2.6018E+00 | 8.804E+00 | -2.3798E+01 | 3.5528E+01 | -2.9929E+01 | 1.516E+01 | 0 |
| 8 | -3.0785 | -3.2962E+00 | 1.8762E+01 | -5.8018E+01 | 9.4388E+01 | -7.8751E+01 | 2.7736E+01 | 0 |
| 9 | -0.19324 | -7.883E-01 | 6.8156E+00 | -1.586E+01 | 2.0799E+01 | -1.4769E+01 | 4.4039E+00 | 0 |
| 10 | -5.9921 | 1.9762E-02 | -4.5851E-01 | 7.883E-01 | -8.0566E-01 | 4.7194E-01 | -1.4134E-01 | 1.6829E-02 |
| 11 | -0.77107 | -2.9422E-01 | -2.2431E-01 | 6.0008E-01 | -6.0749E-01 | 3.2564E-01 | -9.2155E-02 | 1.08E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.35 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.01 | mm | 0.0401 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.42 | mm | 0.0514 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.95 | mm | 0.0076 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.71 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.21 | mm | 0.00968 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
