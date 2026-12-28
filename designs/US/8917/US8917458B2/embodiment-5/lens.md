# Miniature camera lens, 5 elements, 3.03 mm, f/2.45

- lens: US8917458B2/embodiment-5
- source: US8917458B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: 2.45
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.03 mm at f/2.45, with a
half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.69799 | 0.388 | 1.544 / 55.9 | element 1, asphere |
| 2 | -30.9215 | 0.047 | air | asphere |
| 3 | infinity | 0.29 | air | stop |
| 4 | 4.1178 | 0.283 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.62839 | 0.207 | air | asphere |
| 6 | 2.33024 | 0.387 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.85169 | 0.138 | air | asphere |
| 8 | 3.1073 | 0.839 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.6581 | 0.262 | air | asphere |
| 10 | 1.48097 | 0.427 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.73014 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -20 | 1.14693E-01 | -1.93884E-01 | 2.52435E-01 | -2.49278E-01 | 3.40703E-02 | -2.4479E-02 |
| 2 | -1 | -6.57789E-02 | 1.26154E-02 | -3.7096E-02 | -5.16109E-02 | -8.40709E-02 | 1.78476E-03 |
| 4 | -13.9551 | -3.04895E-01 | 4.57847E-02 | 2.79048E-01 | -1.00473E+00 | 8.26479E-01 | -3.8975E-01 |
| 5 | -10.7338 | -1.06573E-01 | -1.13632E-01 | 2.25066E-01 | -4.98317E-01 | 3.03742E-01 | -6.81911E-02 |
| 6 | 1.99784 | -2.11858E-01 | 6.49751E-03 | 2.44403E-01 | -4.70846E-01 | 2.03258E-01 | 2.27958E-02 |
| 7 | -20 | -1.86483E-01 | -8.30706E-02 | 1.18486E-01 | -6.83366E-02 | 4.33975E-02 | 4.14685E-05 |
| 8 | 0.15563 | -6.03089E-02 | 3.76148E-02 | -2.05615E-01 | 3.11609E-01 | -1.69254E-01 | 3.14319E-02 |
| 9 | -3.84187 | -1.23431E-02 | 1.56218E-01 | -1.2506E-01 | 6.52359E-02 | -1.77332E-02 | 1.45742E-03 |
| 10 | -13.4467 | -2.22038E-01 | 1.35161E-02 | 4.37304E-02 | -1.30929E-02 | -4.77009E-03 | 1.74076E-03 |
| 11 | -3.61967 | -1.60301E-01 | 6.69638E-02 | -1.87737E-02 | 2.0354E-03 | 5.76122E-05 | -2.24098E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.58 | mm | 0.0366 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.34 | mm | 0.0347 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.56 | mm | 0.148 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.17 | mm | 0.0174 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.31 | mm | 0.0265 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
