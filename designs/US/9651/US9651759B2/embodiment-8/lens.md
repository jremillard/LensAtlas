# Miniature camera lens, 6 elements, 3.47 mm, f/2.2

- lens: US9651759B2/embodiment-8
- source: US9651759B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.2
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens system,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.47 mm at f/2.2, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.849 | 0.317 | 1.535 / 55.7 | element 1, asphere |
| 2 | 13.518 | 0.103 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 2.006 | 0.458 | 1.544 / 55.9 | element 2, asphere |
| 5 | 8.306 | 0.1 | air | asphere |
| 6 | 1.994 | 0.18 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.985 | 0.432 | air | asphere |
| 8 | -11.311 | 0.649 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.454 | 0.14 | air | asphere |
| 10 | -0.813 | 0.612 | 1.661 / 20.4 | element 5, asphere |
| 11 | -1.377 | 0.1 | air | asphere |
| 12 | 1.349 | 0.696 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.034 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.6617 | -8.1975E-02 | 2.6977E-02 | -2.6561E-02 | 3.9981E-02 | -2.3792E-02 | 3.4854E-03 | 0 |
| 2 | -90 | -1.7193E-01 | 1.009E-01 | -1.003E-02 | -1.4924E-02 | 0 | 0 | 0 |
| 4 | -5.6874 | -3.7971E-02 | -2.9632E-02 | 5.3013E-02 | -8.9578E-02 | 0 | 0 | 0 |
| 5 | -90 | -2.0263E-01 | 1.2562E-01 | -9.6117E-02 | -4.4668E-02 | 6.7472E-02 | -3.6385E-02 | 0 |
| 6 | -7.3216 | -1.6569E-01 | 1.6269E-01 | 3.5609E-04 | -1.1779E-01 | 5.9281E-02 | -4.4587E-05 | 0 |
| 7 | -8.5484 | -1.5303E-02 | -9.654E-03 | 1.549E-01 | -2.033E-01 | 9.8937E-02 | -2.1189E-02 | 0 |
| 8 | 12.307 | -8.9691E-02 | 2.7782E-02 | -2.5297E-02 | -1.1095E-02 | 5.6803E-03 | 6.7531E-02 | -4.6265E-02 |
| 9 | 0.15679 | -3.2237E-02 | 4.7044E-03 | 3.2704E-02 | 2.5719E-02 | -1.2039E-02 | -2.5177E-03 | 0 |
| 10 | -3.0851 | -1.3538E-01 | -3.5664E-02 | 1.388E-01 | -4.1377E-02 | -1.0843E-02 | 3.2357E-06 | -1.225E-03 |
| 11 | -0.35699 | 9.5163E-02 | -3.0821E-02 | 7.4932E-03 | 1.009E-02 | -1.3705E-03 | -2.1171E-03 | 6.1003E-04 |
| 12 | -4.1377 | -1.4129E-01 | 5.5091E-02 | -3.8222E-02 | 2.0929E-02 | -6.0245E-03 | 8.1686E-04 | -4.1758E-05 |
| 13 | -3.1823 | -8.2154E-02 | 3.051E-02 | -1.0202E-02 | 2.4336E-03 | -3.663E-04 | 2.9323E-05 | -9.4171E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1582.54 | mm | 12.7 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.74 | mm | 0.0379 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 100.23 | mm | 0.802 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.27 | mm | 0.0422 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -37.22 | mm | 0.298 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated -36.7468): weak meniscus element, very sensitive to
  the rounded radii (printed -37.22, table gives -36.75).
