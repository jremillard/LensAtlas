# Miniature camera lens, 4 elements, 2.658 mm, f/2

- lens: US9632286B2/embodiment-9
- source: US9632286B2
- example: Embodiment 9, TABLE-US-00031 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.658
- f_number: 2
- half_field_deg: 40.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.658 mm at
f/2, with a half field of 40.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.181 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05143 | air | stop |
| 2 | 1.65239 | 0.68458 | 1.535 / 56.07 | element 1, asphere |
| 3 | -38 | 0.16959 | air | asphere |
| 4 | 38 | 0.31241 | 1.642 / 22.46 | element 2, asphere |
| 5 | 4.76679 | 0.18447 | air | asphere |
| 6 | -1.4738 | 0.59547 | 1.544 / 56.09 | element 3, asphere |
| 7 | -0.77811 | 0.09113 | air | asphere |
| 8 | 1.76915 | 0.49377 | 1.544 / 56.09 | element 4, asphere |
| 9 | 0.77444 | 0.31077 | air | asphere |
| 10 | infinity | 0.22 | 1.517 / 64.13 |  |
| 11 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -24.51847 | 5.357718E-01 | -1.337213E+00 | 2.01644E+00 | -1.621273E+00 | 0 | 0 | 0 |
| 3 | 0 | -3.301155E-01 | -1.556627E-01 | -5.827581E-02 | 7.062539E-01 | -6.228354E-01 | 0 | 0 |
| 4 | 0 | -4.038124E-01 | -1.313895E+00 | 1.823657E+00 | 2.441617E+00 | -5.033891E+00 | 2.303746E+00 | 0 |
| 5 | -0.191248 | 2.163507E-01 | -1.752983E+00 | 3.843413E+00 | -5.853929E+00 | 5.548436E+00 | -2.148259E+00 | 0 |
| 6 | 0 | 8.85514E-01 | -1.773162E+00 | 3.390439E+00 | -6.714037E+00 | 7.547366E+00 | -3.144088E+00 | 0 |
| 7 | -3.526982 | 1.23406E-03 | -5.269971E-01 | -5.495531E-01 | 9.781331E+00 | -2.840579E+01 | 4.07877E+01 | -3.190778E+01 |
| 8 | 0 | 5.394487E-02 | -2.206892E+00 | 6.278603E+00 | -1.019416E+01 | 1.04482E+01 | -6.852117E+00 | 2.795951E+00 |
| 9 | -2.320668 | -4.924869E-01 | 5.495448E-01 | -4.08471E-01 | 1.733107E-01 | -3.159451E-02 | -3.265385E-03 | 2.298764E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 1.30054E+01 | -2.170436E+00 |
| 8 | -6.482533E-01 | 6.530804E-02 |
| 9 | -2.724686E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.658 | mm | 0.0106 | printed | TABLE-US-00031 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00031 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.447 | mm | 0.0676 | printed | TABLE-US-00031 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.319 | mm | 0.0186 | printed | TABLE-US-00031 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.06 | mm | 0.0245 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -8.52121): patent's f2 is at the 555 nm reference
  wavelength, indices are d-line.
