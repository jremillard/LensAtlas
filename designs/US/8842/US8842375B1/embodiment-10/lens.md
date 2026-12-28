# Miniature camera lens, 5 elements, 3.99 mm, f/2.63

- lens: US8842375B1/embodiment-10
- source: US8842375B1
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.99
- f_number: 2.63
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.99 mm at f/2.63, with a half field of
37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.187 | air | stop |
| 2 | 1.483 | 0.353 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.26 | 0.295 | air | asphere |
| 4 | 2.935 | 0.2 | 1.633 / 23.4 | element 2, asphere |
| 5 | 1.845 | 0.278 | air | asphere |
| 6 | -14.895 | 0.444 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.868 | 0.298 | air | asphere |
| 8 | -1.045 | 0.455 | 1.633 / 23.4 | element 4, asphere |
| 9 | -1.693 | 0.164 | air | asphere |
| 10 | 1.621 | 0.8 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.456 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.716 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.7811 | 1.2651E-01 | -9.7804E-04 | 7.9437E-02 | -1.4948E-01 | 2.3221E-01 | -1.2312E-01 | 0 |
| 3 | -5.1688 | -1.7264E-02 | 3.0386E-02 | 4.4658E-02 | -2.4022E-01 | 3.988E-01 | -2.8924E-01 | 0 |
| 4 | -30 | -1.4024E-01 | -1.0495E-01 | 1.3207E-02 | 2.476E-01 | -5.5114E-01 | 2.3396E-01 | 0 |
| 5 | 2.458 | -2.9491E-01 | 1.342E-01 | -2.8075E-01 | 4.5301E-01 | -5.3215E-01 | 1.8587E-01 | 0 |
| 6 | -1 | -5.108E-02 | -8.1513E-02 | 2.3147E-01 | -1.3609E-01 | 6.0525E-02 | -6.1159E-02 | 0 |
| 7 | -3.5848 | -4.2851E-02 | -2.3292E-01 | 4.7681E-01 | -2.0759E-01 | -2.196E-03 | 9.7445E-03 | 0 |
| 8 | -3.1576 | 1.278E-01 | -6.8325E-01 | 1.46E+00 | -1.3191E+00 | 5.7075E-01 | -9.9386E-02 | 0 |
| 9 | -9.2635 | -2.6651E-01 | 2.6078E-01 | -1.3915E-01 | 8.833E-02 | -3.6286E-02 | 5.426E-03 | 0 |
| 10 | -1.3087 | -4.2721E-01 | 2.8283E-01 | -1.5026E-01 | 5.21E-02 | -9.1456E-03 | 5.6385E-04 | 1.0068E-05 |
| 11 | -0.65742 | -2.6096E-01 | 1.1632E-01 | -4.4594E-02 | 1.1134E-02 | -1.7406E-03 | 1.5193E-04 | -5.8802E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.99 | mm | 0.016 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.45 | mm | 0.0676 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.94 | mm | 0.0475 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 38.44 | mm | 0.308 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 38.7564): very weak element 5, rounded radii and
  thickness cannot reproduce 38.44 better (table 38.76).
