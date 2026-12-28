# Miniature camera lens, 6 elements, 4.96 mm, f/2.3

- lens: US10678020B2/example-4
- source: US10678020B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.96
- f_number: 2.3
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.96 mm at f/2.3, with a half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5026 | 0.8904 | 1.544 / 55.86 | element 1, asphere |
| 2 | -5.9651 | 0.04 | air | asphere |
| 3 | 13.1676 | 0.207 | 1.661 / 20.37 | element 2, stop, asphere |
| 4 | 2.4683 | 0.2851 | air | asphere |
| 5 | 13.726 | 0.2871 | 1.535 / 55.66 | element 3, asphere |
| 6 | 7.8046 | 0.6531 | air | asphere |
| 7 | -2.8775 | 0.2 | 1.544 / 55.86 | element 4, asphere |
| 8 | -180 | 0.3454 | air | asphere |
| 9 | 13.7361 | 0.3461 | 1.661 / 20.37 | element 5, asphere |
| 10 | -8.9841 | 0.2541 | air | asphere |
| 11 | -6.9943 | 0.27 | 1.535 / 55.66 | element 6, asphere |
| 12 | 10.472 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.17 |  |
| 14 | infinity | 0.4224 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.243291 | 3.345436E-02 | 5.136438E-03 | -1.703369E-02 | 2.449009E-02 | -2.138486E-02 | 8.283905E-03 | -9.368945E-04 |
| 2 | -0.3981458 | 4.51947E-03 | 1.783724E-01 | -4.465511E-01 | 6.080996E-01 | -4.932983E-01 | 2.247687E-01 | -4.398784E-02 |
| 3 | 0 | 2.031833E-02 | 2.461385E-01 | -4.871715E-01 | 4.931178E-01 | -2.17169E-01 | -7.276611E-03 | 2.936294E-02 |
| 4 | 1.893028 | 8.205959E-02 | 1.603189E-01 | -1.239849E-01 | 3.160078E-02 | 1.811286E-01 | -2.992564E-01 | 2.716118E-01 |
| 5 | 0 | 9.591659E-02 | 4.55777E-02 | 1.255128E-02 | -1.049472E-01 | 9.766178E-02 | 0 | 0 |
| 6 | 0 | -3.369562E-02 | 3.448572E-03 | -1.036999E-01 | 9.011875E-03 | -3.48856E-02 | 0 | 0 |
| 7 | 9.437693 | -4.696156E-01 | 5.09743E-01 | -1.886331E-01 | -1.342362E-01 | -2.091269E-01 | 0 | 0 |
| 8 | 98.99756 | -4.755401E-01 | 6.197621E-01 | -1.257407E-01 | -1.654253E-01 | 5.867473E-02 | 0 | 0 |
| 9 | 0 | -1.331935E-01 | -3.399897E-01 | 8.014409E-01 | -9.40533E-01 | 6.207794E-01 | -1.689167E-01 | 0 |
| 10 | 46.29869 | -5.744238E-02 | -3.004777E-01 | 4.83985E-01 | -3.990654E-01 | 1.894554E-01 | -3.687053E-02 | 0 |
| 11 | 8.042867 | -3.112047E-01 | 2.051553E-01 | 3.179146E-02 | -6.246174E-02 | 1.441722E-02 | 0 | 0 |
| 12 | 45.66465 | -3.412887E-01 | 2.819516E-01 | -1.306701E-01 | 3.287107E-02 | -4.486801E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.96 | mm | 0.0198 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.86 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 18.0 deg | 1.66 | mm | 0.0332 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.866764): printed bf is the table distance from r12 to the
  image plane with the filter in air (0.861), not the paraxial focus (0.867).
