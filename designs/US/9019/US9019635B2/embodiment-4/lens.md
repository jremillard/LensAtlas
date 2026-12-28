# Miniature camera lens, 6 elements, 4.51 mm, f/2.02

- lens: US9019635B2/embodiment-4
- source: US9019635B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.51
- f_number: 2.02
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens assembly
and optical imaging device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.51 mm
at f/2.02, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.352 | air | stop |
| 2 | 1.853 | 0.746 | 1.572 / 55.2 | element 1, asphere |
| 3 | 15.745 | 0.06 | air | asphere |
| 4 | -19.407 | 0.215 | 1.64 / 23.3 | element 2, asphere |
| 5 | 8.941 | 0.468 | air | asphere |
| 6 | 21.829 | 0.423 | 1.64 / 23.3 | element 3, asphere |
| 7 | 86.509 | 0.302 | air | asphere |
| 8 | -1.542 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.269 | 0.03 | air | asphere |
| 10 | 7 | 1.13 | 1.572 / 55.2 | element 5, asphere |
| 11 | -1.812 | 0.579 | air | asphere |
| 12 | -1.632 | 0.4 | 1.535 / 55.7 | element 6, asphere |
| 13 | 8.075 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.21338 | -1.7058E-03 | -5.5709E-03 | 9.7222E-03 | -1.9682E-02 | 1.5323E-02 | -6.7607E-03 |
| 3 | -1 | -6.1351E-02 | 5.9396E-02 | -8.3004E-03 | -4.4229E-02 | 3.0996E-02 | -7.9932E-03 |
| 4 | -22.783 | -6.2574E-02 | 1.5609E-01 | -1.0045E-01 | 9.7504E-03 | 2.9046E-02 | -1.0377E-02 |
| 5 | 4.4683 | -1.8317E-02 | 9.3995E-02 | -6.0048E-02 | 1.5484E-02 | 3.5411E-03 | 7.1008E-03 |
| 6 | -1 | -1.2664E-01 | -1.8897E-02 | -1.2293E-02 | 3.0394E-03 | -1.0612E-02 | 1.5373E-02 |
| 7 | -1 | -7.7997E-02 | -2.2737E-02 | 1.696E-02 | -4.7022E-03 | -3.5135E-03 | 3.6075E-03 |
| 8 | -2.1264 | 2.1995E-01 | -1.8219E-01 | 1.3951E-01 | -7.7541E-02 | 2.3205E-02 | -2.9427E-03 |
| 9 | -6.276 | 1.1331E-01 | -6.8791E-02 | 4.4231E-02 | -2.0502E-02 | 4.851E-03 | -4.4455E-04 |
| 10 | -1 | -7.0161E-02 | 4.1094E-02 | -1.7553E-02 | 3.5266E-03 | -8.1573E-05 | -3.8794E-05 |
| 11 | -3.0064 | -1.9944E-02 | 3.5999E-03 | 9.5894E-03 | -4.4407E-03 | 7.5741E-04 | -4.7118E-05 |
| 12 | -3.1195 | -3.2657E-03 | 7.095E-03 | -1.0027E-03 | 1.4883E-05 | 6.0331E-06 | -3.3714E-07 |
| 13 | -1.4377 | -1.6303E-02 | 3.2525E-03 | -7.2651E-04 | 9.3892E-05 | -6.3203E-06 | 1.6907E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.51 | mm | 0.018 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.54 | mm | 0.0763 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 45.52 | mm | 0.364 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.69 | mm | 0.0695 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
