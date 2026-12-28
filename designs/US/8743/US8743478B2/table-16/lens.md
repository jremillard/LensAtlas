# Miniature camera lens, 5 elements, 4.45 mm, f/3.22

- lens: US8743478B2/table-16
- source: US8743478B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 3.22
- half_field_deg: 28.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.45 mm at f/3.22, with a half field of
28.7 degrees.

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
- Half field: 28.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.63865 | 0.573 | 1.544 / 55.9 | element 1, asphere |
| 2 | -27.46936 | 0.07 | air | asphere |
| 3 | infinity | 0.071 | air | stop |
| 4 | 10.089853 | 0.414 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.911857 | 0.209 | air | asphere |
| 6 | -14.310631 | 0.718 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.395472 | 0.313 | air | asphere |
| 8 | 10.989011 | 0.404 | 1.607 / 26.6 | element 4, asphere |
| 9 | -90.09009 | 0.571 | air | asphere |
| 10 | 17.111567 | 0.707 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.10489 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.366023 | -4.85078E-03 | 7.11596E-03 | -2.21036E-02 | 3.65925E-02 | -2.38189E-02 | 0 | 0 |
| 2 | -19.9951 | -1.45884E-02 | 3.11616E-02 | 2.27265E-02 | -1.18546E-01 | 8.90471E-02 | 0 | 0 |
| 4 | 63.2623 | -1.20935E-01 | 1.28812E-01 | -2.13314E-01 | 3.89854E-01 | -3.85898E-01 | 0 | 0 |
| 5 | 1.09364 | -1.37739E-01 | 6.72334E-02 | -2.80833E-02 | -2.97941E-02 | 2.62832E-01 | 0 | 0 |
| 6 | -20 | -8.8016E-02 | -1.82389E-01 | 5.65492E-01 | -1.27337E+00 | 1.45486E+00 | 0 | 0 |
| 7 | -4.23008 | -1.09047E-01 | -3.47073E-02 | 5.54561E-02 | -2.70381E-03 | 1.01805E-02 | 0 | 0 |
| 8 | -19.9999 | -4.69959E-02 | -5.09155E-02 | 8.4553E-02 | -1.65643E-02 | -1.12117E-02 | 3.44416E-03 | 0 |
| 9 | 20 | -3.52395E-02 | -2.80445E-02 | 7.72181E-02 | -4.37089E-02 | 1.2148E-02 | -1.77911E-03 | 0 |
| 10 | 1.65493 | -2.34936E-01 | 3.97669E-02 | 2.05252E-02 | -3.36388E-03 | -4.20622E-03 | -7.56833E-04 | 6.98503E-04 |
| 11 | -8.32051 | -1.13465E-01 | 3.53511E-02 | -7.80932E-03 | 6.5944E-04 | 3.74149E-05 | -2.24339E-05 | 1.97035E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.14 | mm | 0.0651 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.15 | mm | 0.129 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.49 | mm | 0.0359 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
