# Miniature camera lens, 6 elements, 2.996 mm

- lens: US9235200B2/example-3
- source: US9235200B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.996
- f_number: 2.31
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.996 mm.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.55207 | 0.275 | 1.63351 / 23.63 | element 1, asphere |
| 2 | 2.41639 | 0.13 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 2.77972 | 0.472 | 1.54492 / 55.89 | element 2, asphere |
| 5 | -2.97553 | 0.477 | air | asphere |
| 6 | -1.60013 | 0.275 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 58.41343 | 0.07 | air | asphere |
| 8 | -6.21557 | 0.396 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -2.37418 | 0.078 | air | asphere |
| 10 | 16.37919 | 0.645 | 1.54492 / 55.89 | element 5, asphere |
| 11 | -1.08308 | 0.141 | air | asphere |
| 12 | 2.17365 | 0.4 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.71145 | 0.6 | air | asphere |
| 14 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.439 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.985563529 | -4.0665152E-03 | -3.3714155E-02 | 2.2573666E-01 | -4.6800891E-01 | 1.9948274E-01 | 5.9309597E-01 | -9.238385E-01 |
| 2 | -6.5160018 | 6.2201425E-03 | -1.3578009E-02 | 7.1760324E-01 | -9.7663917E-01 | -3.6875016E+00 | 1.5247604E+01 | -2.0294338E+01 |
| 4 | -13.437747 | -2.5644617E-02 | 2.7693403E-01 | -6.4966757E-01 | 1.0019489E+00 | -4.4483844E-01 | -1.447421E+00 | 2.3470907E+00 |
| 5 | -0.86420971 | 2.2766328E-03 | -1.805182E-01 | 3.1215774E-03 | 1.0260676E-01 | -2.1366117E-01 | -7.1230535E-01 | 1.7279465E+00 |
| 6 | -6.2878637 | -5.5851446E-02 | -7.3820176E-01 | 7.575787E-01 | -1.3742338E+00 | 5.6083293E-01 | 3.8372045E+00 | -5.9335989E+00 |
| 7 | -51.000009 | -9.3257124E-02 | -1.0219489E+00 | 1.8298823E+00 | -1.3790737E+00 | 5.5650432E-01 | -1.7814926E-01 | 2.2331641E-01 |
| 8 | 19.610525 | -1.2937049E-01 | -2.3328629E-01 | -3.5613778E-01 | 3.1363791E+00 | -3.9809999E+00 | 9.4704629E-01 | 1.1298323E+00 |
| 9 | -13.179338 | -1.6678994E-01 | 1.0451027E-01 | -9.3347604E-01 | 1.8608111E+00 | -8.4117569E-01 | -3.2163284E-01 | -3.5717975E-02 |
| 10 | -47.388769 | -1.270668E-01 | -1.2119665E-01 | -5.1164961E-02 | 2.8155381E-01 | -8.1425202E-03 | -1.3708264E-01 | -5.3132467E-02 |
| 11 | -2.4422319 | -3.257399E-01 | 7.5979481E-01 | -7.8688663E-01 | 1.6746444E-01 | 1.6063432E-01 | -7.3343017E-03 | -4.3030323E-02 |
| 12 | -3.3699678 | -3.2036975E-01 | 5.0940062E-02 | -6.6519033E-02 | 2.2904326E-01 | -1.7811623E-01 | 6.1223608E-02 | -9.9887308E-03 |
| 13 | -3.9770477 | 4.1308481E-02 | -3.8153403E-01 | 3.8237445E-01 | -1.3524578E-01 | -1.6862079E-02 | 2.7580667E-02 | -7.8584591E-03 |

| surface | A10 |
|---|---|
| 1 | 3.8331847E-01 |
| 2 | 9.7055228E+00 |
| 4 | -1.1909512E+00 |
| 5 | -1.1735716E+00 |
| 6 | 2.6679003E+00 |
| 7 | -1.5605417E-01 |
| 8 | -5.6680793E-01 |
| 9 | 1.9832979E-01 |
| 10 | 6.0287418E-02 |
| 11 | 7.1856483E-03 |
| 12 | 6.2595684E-04 |
| 13 | 7.5621825E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.996 | mm | 0.012 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.204 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
