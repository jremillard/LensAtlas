# Miniature camera lens, 6 elements, 3.9 mm, f/2.19

- lens: US10310229B2/embodiment-3
- source: US10310229B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.19
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.9 mm at f/2.19, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.181 | 0.2 | 1.66 / 20.3 | element 1, asphere |
| 2 | 1.843 | 0.411 | air | asphere |
| 3 | infinity | -0.246 | air | stop |
| 4 | 1.374 | 0.579 | 1.544 / 55.9 | element 2, asphere |
| 5 | 39.988 | 0.05 | air | asphere |
| 6 | 9.41 | 0.227 | 1.66 / 20.3 | element 3, asphere |
| 7 | 3.956 | 0.494 | air | asphere |
| 8 | 11.556 | 0.283 | 1.66 / 20.3 | element 4, asphere |
| 9 | 8.864 | 0.341 | air | asphere |
| 10 | 30.724 | 0.402 | 1.66 / 20.3 | element 5, asphere |
| 11 | 11.547 | 0.292 | air | asphere |
| 12 | 1.884 | 0.698 | 1.534 / 55.9 | element 6, asphere |
| 13 | 1.338 | 0.32 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.6752 | -7.474E-02 | -8.8057E-03 | -7.8442E-03 | 3.0671E-02 | -1.9661E-02 | 3.609E-03 | 0 |
| 2 | -6.3565 | -7.558E-02 | -4.5378E-02 | 5.4041E-02 | 7.6744E-03 | -3.409E-02 | 1.3908E-02 | -1.3806E-03 |
| 4 | -0.96403 | -6.2317E-03 | 8.1679E-03 | 9.8338E-02 | -2.6675E-01 | 3.502E-01 | -2.0417E-01 | 0 |
| 5 | -89.985 | -9.4747E-02 | 2.5199E-01 | -6.1879E-01 | 1.1176E+00 | -1.1336E+00 | 4.0313E-01 | 0 |
| 6 | -90 | -1.0662E-01 | 3.311E-01 | -6.3648E-01 | 1.1852E+00 | -1.2398E+00 | 4.9949E-01 | 0 |
| 7 | -6.0405 | -6.8761E-03 | 1.8932E-01 | -2.9261E-01 | 6.3779E-01 | -7.1336E-01 | 3.6515E-01 | 0 |
| 8 | -76.687 | -1.128E-01 | 1.5182E-02 | -4.4075E-02 | 9.4883E-02 | -2.2237E-01 | 2.1807E-01 | -7.8632E-02 |
| 9 | 15.138 | -1.2106E-01 | 1.6695E-02 | -3.6393E-02 | 3.6542E-02 | -3.9961E-02 | 1.9769E-02 | 0 |
| 10 | -35.391 | -9.4722E-02 | 1.0157E-03 | 1.8045E-01 | -6.4838E-01 | 8.0605E-01 | -4.8528E-01 | 1.1147E-01 |
| 11 | -1 | -2.8291E-01 | 4.8173E-01 | -5.8808E-01 | 4.312E-01 | -1.9448E-01 | 4.8815E-02 | -5.0964E-03 |
| 12 | -12.076 | -2.9688E-01 | 2.0718E-01 | -9.8703E-02 | 3.0931E-02 | -5.7899E-03 | 5.8617E-04 | -2.4859E-05 |
| 13 | -5.7491 | -1.0331E-01 | 4.6468E-02 | -1.4717E-02 | 2.7601E-03 | -2.8864E-04 | 1.3391E-05 | -8.9513E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.56 | mm | 0.188 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.51 | mm | 0.0841 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -60.15 | mm | 0.481 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -28.25 | mm | 0.226 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.59 | mm | 0.125 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
