# Miniature camera lens, 5 elements, 3.42 mm, f/2.25

- lens: US9195031B2/example-6
- source: US9195031B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 2.25
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.42 mm at f/2.25, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.185 | air | stop |
| 2 | 1.433 | 0.526 | 1.544 / 55.57 | element 1, asphere |
| 3 | 9.744 | 0.05 | air | asphere |
| 4 | 14.565 | 0.227 | 1.635 / 23.97 | element 2, asphere |
| 5 | 3.073 | 0.332 | air | asphere |
| 6 | 4.776 | 0.342 | 1.544 / 55.57 | element 3, asphere |
| 7 | 4.75 | 0.314 | air | asphere |
| 8 | -3.361 | 0.542 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.824 | 0.217 | air | asphere |
| 10 | -17.345 | 0.395 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.021 | 0.25 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.778 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.1884 | -1.983E-02 | 3.925E-02 | -1.824E-01 | 1.898E-02 | 4.155E-01 | -5.683E-01 |
| 3 | 0 | -3.297E-01 | 1.139E+00 | -3.671E+00 | 6.682E+00 | -6.713E+00 | 2.721E+00 |
| 4 | 0 | -3.758E-01 | 1.574E+00 | -4.267E+00 | 7.08E+00 | -6.724E+00 | 2.842E+00 |
| 5 | -2.54 | -1.109E-01 | 7.317E-01 | -1.313E+00 | 1.65E+00 | -1.373E+00 | 6.327E-01 |
| 6 | 0 | -2.313E-01 | 4.753E-02 | -1.595E-02 | 4.694E-03 | 5.659E-02 | -7.73E-02 |
| 7 | 0 | -1.435E-01 | -8.709E-03 | -1.635E-01 | 3.419E-01 | -3.612E-01 | 1.424E-01 |
| 8 | 0 | 1.494E-02 | 3.304E-02 | -7.027E-02 | -6.856E-04 | 0 | 0 |
| 9 | -3.482 | -1.297E-01 | 1.068E-01 | -3.537E-03 | -9.146E-03 | -2.653E-03 | 1.297E-03 |
| 10 | 0 | -1.157E-01 | 2.83E-02 | 6.151E-03 | -3.397E-03 | 4.998E-04 | -2.479E-05 |
| 11 | -7.586 | -1.091E-01 | 4.675E-02 | -1.59E-02 | 3.329E-03 | -4.084E-04 | 2.282E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0137 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.17 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.3 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.61515): table 6 prints ih = 2.93 with ω = 37.3, which the
  prescription cannot give at f = 3.42 (2.62); the pair looks carried over from Examples 1 to 5.
