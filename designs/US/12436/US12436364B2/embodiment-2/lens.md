# Telephoto lens, 4 elements, 16.32 mm, f/2.58

- lens: US12436364B2/embodiment-2
- source: US12436364B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.32
- f_number: 2.58
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 16.32 mm at f/2.58, with a half field of 10 degrees.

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
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.261 | air | stop |
| 2 | 15.0695 | 1.388 | 1.517 / 64.2 | element 1, asphere |
| 3 | -20.6539 | 0.065 | air | asphere |
| 4 | 3.9716 | 1.169 | 1.544 / 56 | element 2, asphere |
| 5 | 7.0671 | 0.09 | air | asphere |
| 6 | 5.5093 | 0.685 | 1.587 / 28.3 | element 3, asphere |
| 7 | 2.4269 | 1.194 | air | asphere |
| 8 | 10.3443 | 0.476 | 1.544 / 56 | element 4, asphere |
| 9 | 24.6416 | 0.59 | air | asphere |
| 10 | infinity | 0.352 | air |  |
| 11 | infinity | 12.912 | 1.516 / 64.1 |  |
| 12 | infinity | 0.51 | air |  |
| 13 | infinity | 0.21 | 1.516 / 64.1 |  |
| 14 | infinity | 0.435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 6.67259 | 1.793497E-04 | -1.506447E-04 | -4.060574E-08 | 6.850996E-07 | 0 | 0 | 0 |
| 3 | 14.6129 | -1.421548E-03 | -1.502244E-05 | 3.460925E-06 | 6.260452E-07 | 0 | 0 | 0 |
| 4 | -2.71459 | 2.928751E-03 | 1.997482E-04 | -5.224863E-05 | 2.286471E-05 | -6.556491E-06 | 6.198951E-07 | -1.879197E-08 |
| 5 | -1.35641 | 2.922826E-02 | -2.426321E-02 | 1.474054E-02 | -5.742734E-03 | 1.489864E-03 | -2.735211E-04 | 3.552207E-05 |
| 6 | -1.58278 | 2.790666E-02 | -3.205676E-02 | 1.777836E-02 | -6.393555E-03 | 1.443132E-03 | -1.805665E-04 | 6.601817E-06 |
| 7 | 0 | 5.641509E-04 | -1.819255E-02 | 7.485294E-03 | -2.503778E-03 | 5.249888E-04 | -9.816645E-06 | -2.114512E-05 |
| 8 | 0 | 2.183794E-02 | -5.72406E-03 | 2.551878E-04 | 3.420866E-04 | -4.456056E-04 | 2.261572E-04 | -5.514973E-05 |
| 9 | 0 | 1.77539E-02 | -2.899173E-03 | -3.426986E-04 | 4.70418E-04 | -4.451055E-04 | 2.189879E-04 | -5.491709E-05 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 5 | -3.070094E-06 | 1.552949E-07 | -3.407528E-09 |
| 6 | 1.236821E-06 | -1.684395E-07 | 6.489548E-09 |
| 7 | 4.229622E-06 | -2.721602E-07 | 0 |
| 8 | 6.70884E-06 | -3.340838E-07 | 0 |
| 9 | 6.979302E-06 | -3.640456E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.32 | mm | 0.0653 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 17.08 | mm | 0.137 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.71 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.05 | mm | 0.0644 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 32.39 | mm | 0.259 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
