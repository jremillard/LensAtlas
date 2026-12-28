# Miniature camera lens, 6 elements, 4.32 mm, f/1.85

- lens: US10073249B2/embodiment-6
- source: US10073249B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: 1.85
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.32 mm at f/1.85, with a half field of 42.3 degrees.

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
- Half field: 42.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.756 | 0.735 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.482 | 0.05 | air | asphere |
| 3 | 2.268 | 0.849 | 1.544 / 55.9 | element 2, asphere |
| 4 | 3.596 | 0.15 | air | asphere |
| 5 | infinity | 0.126 | air | stop |
| 6 | 2.657 | 0.341 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.711 | 0.354 | air | asphere |
| 8 | 14.568 | 1.7 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.796 | 0.159 | air | asphere |
| 10 | -1.177 | 0.663 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.398 | 0.101 | air | asphere |
| 12 | 3.291 | 0.764 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.367 | 1.038 | air | asphere |
| 14 | infinity | 0.26 | 1.517 / 64.2 |  |
| 15 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.435 | 2.6014E-03 | 1.5997E-04 | 2.3393E-05 | -1.6059E-06 | 0 | 0 | 0 |
| 2 | -9.9373 | 3.0207E-03 | 7.5623E-04 | -4.5192E-05 | 1.4852E-05 | 0 | 0 | 0 |
| 3 | -1.0439 | -1.214E-02 | 9.9966E-03 | -4.28E-03 | 2.2906E-03 | -6.1767E-04 | 1.1997E-04 | 0 |
| 4 | 2.4694 | -5.0622E-02 | 1.2232E-02 | -2.2076E-03 | -7.7304E-04 | 8.5843E-04 | -1.4849E-04 | 0 |
| 6 | 1.1034 | -5.7027E-02 | -1.2972E-02 | -6.0495E-03 | 3.9027E-03 | -1.2903E-03 | -1.3786E-04 | 0 |
| 7 | -0.88783 | -2.1576E-02 | -1.5103E-02 | 4.8299E-04 | 1.9546E-03 | -1.1333E-03 | 1.5057E-04 | 0 |
| 8 | 19.184 | 1.7779E-04 | -5.0915E-04 | 5.3045E-03 | -1.9931E-03 | -5.9223E-05 | 1.3258E-04 | -1.4315E-05 |
| 9 | -0.92266 | 1.3146E-02 | -3.0804E-03 | 2.6091E-03 | -1.405E-03 | 1.0724E-04 | 3.3346E-05 | 0 |
| 10 | -2.562 | 1.4105E-02 | -1.6859E-03 | 4.2203E-03 | -3.729E-03 | 1.053E-03 | -1.5201E-04 | 2.2596E-06 |
| 11 | -3.7351 | -3.7962E-04 | 1.6215E-02 | -6.3814E-03 | 1.6443E-03 | -2.4268E-04 | 1.4219E-05 | 2.454E-08 |
| 12 | -0.52601 | -9.3894E-02 | 3.3553E-02 | -1.0063E-02 | 2.0568E-03 | -2.4813E-04 | 1.5958E-05 | -4.2568E-07 |
| 13 | -5.7235 | -3.241E-02 | 9.8838E-03 | -2.4047E-03 | 3.7709E-04 | -3.6813E-05 | 2.0219E-06 | -4.7089E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -37.8 | mm | 0.302 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.21 | mm | 0.0737 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 60 | mm | 0.48 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 68.64 | mm | 0.549 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.99 | mm | 0.0399 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
