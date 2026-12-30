# Miniature camera lens, 7 elements, 4.302 mm, f/1.95

- lens: US11181719B2/example-25
- source: US11181719B2
- example: Example 25, TABLE-US-00049 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.302
- f_number: 1.95
- half_field_deg: 40.23
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.302 mm at f/1.95, with a
half field of 40.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.76028791 | 0.6171815 | 1.546 / 56.114 | element 1, asphere |
| 2 | 14.12333348 | 0.025 | air | asphere |
| 3 | 5.834118934 | 0.23 | 1.667 / 20.353 | element 2, asphere |
| 4 | 3.122671446 | 0.3733379 | air | stop, asphere |
| 5 | -49.94173366 | 0.3798697 | 1.546 / 56.114 | element 3, asphere |
| 6 | -15.18699611 | 0.1809039 | air | asphere |
| 7 | 23.36800299 | 0.3031664 | 1.667 / 20.353 | element 4, asphere |
| 8 | 12.20982926 | 0.3354305 | air | asphere |
| 9 | -4.394771982 | 0.4728905 | 1.546 / 56.114 | element 5, asphere |
| 10 | -1.598299305 | 0.025 | air | asphere |
| 11 | -6.081499124 | 0.5446656 | 1.546 / 56.114 | element 6, asphere |
| 12 | -3.014533539 | 0.2724323 | air | asphere |
| 13 | -6.149442968 | 0.42237 | 1.546 / 56.114 | element 7, asphere |
| 14 | 1.636694252 | 0.1933361 | air | asphere |
| 15 | infinity | 0.21 | 1.518 / 64.197 |  |
| 16 | infinity | 0.6544156 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0054 | 2.246E-02 | 2.216E-02 | -6.96E-02 | 1.6036E-01 | -2.238E-01 | 1.8065E-01 | -7.91E-02 |
| 2 | -1.5097 | -1.275E-01 | 3.975E-01 | -6.982E-01 | 6.8012E-01 | -3.22E-01 | 2.875E-02 | 2.904E-02 |
| 3 | 6.02943 | -1.63E-01 | 4.5041E-01 | -8.514E-01 | 1.05249E+00 | -8.203E-01 | 4.2351E-01 | -1.38E-01 |
| 4 | -0.8846 | -4.49E-02 | 3.929E-02 | 1.5739E-01 | -6.934E-01 | 1.31707E+00 | -1.3069E+00 | 6.7995E-01 |
| 5 | 0 | -5.13E-02 | -1.93E-02 | -1.6E-02 | 4.29E-03 | 3.41E-03 | -1.55E-02 | 3.192E-02 |
| 6 | 0 | -1.089E-01 | -5.69E-02 | 3.5761E-01 | -9.255E-01 | 1.19468E+00 | -8.604E-01 | 3.3221E-01 |
| 7 | -7.5 | -2.139E-01 | -1.07E-02 | 1.7878E-01 | -1.827E-01 | -1.159E-01 | 3.046E-01 | -1.897E-01 |
| 8 | -43.341 | -1.402E-01 | -6.1E-02 | 2.777E-01 | -4.123E-01 | 3.523E-01 | -1.857E-01 | 5.641E-02 |
| 9 | -35.081 | -6.02E-02 | 7.357E-02 | -1.046E-01 | 1.0843E-01 | -7.26E-02 | 2.553E-02 | -4.1E-03 |
| 10 | -1.5734 | 1.6205E-01 | -2.197E-01 | 1.8955E-01 | -1.07E-01 | 3.959E-02 | -9.1E-03 | 1.13E-03 |
| 11 | 0.51533 | 2.1373E-01 | -3.167E-01 | 2.3989E-01 | -1.217E-01 | 3.837E-02 | -6.9E-03 | 6.6E-04 |
| 12 | -1.1466 | 1.9671E-01 | -2.565E-01 | 1.5417E-01 | -5.32E-02 | 1.146E-02 | -1.5E-03 | 1.2E-04 |
| 13 | -0.9056 | -7.7E-03 | -2.094E-01 | 1.8829E-01 | -7.49E-02 | 1.671E-02 | -2.2E-03 | 1.5E-04 |
| 14 | -1.2797 | -2.192E-01 | 1.0065E-01 | -3.38E-02 | 8.78E-03 | -1.8E-03 | 2.6E-04 | -2E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.412E-02 | 0 |
| 2 | -7.6E-03 | 0 |
| 3 | 2.13E-02 | 0 |
| 4 | -1.43E-01 | 0 |
| 5 | -1.28E-02 | 0 |
| 6 | -5.47E-02 | 0 |
| 7 | 4.049E-02 | 0 |
| 8 | -7.1E-03 | 0 |
| 9 | 2.2E-04 | 0 |
| 10 | -6E-05 | 0 |
| 11 | -3E-05 | 0 |
| 12 | -4E-06 | 0 |
| 13 | -5E-06 | 0 |
| 14 | 1.3E-06 | -3E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.302 | mm | 0.0172 | printed | TABLE-US-00049 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00049 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.428 | mm | 0.0834 | printed | TABLE-US-00049 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 39.821 | mm | 0.319 | printed | TABLE-US-00049 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -38.762 | mm | 0.31 | printed | TABLE-US-00049 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.342 | mm | 0.0347 | printed | TABLE-US-00049 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.303 | mm | 0.0824 | printed | TABLE-US-00049 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.323 | mm | 0.0186 | printed | TABLE-US-00049 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.23 deg | 3.728 | mm | 0.0746 | printed | TABLE-US-00049 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Index: the patent does not say for which light it is. All 3 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
