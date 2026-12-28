# Miniature camera lens, 5 elements, 3.79 mm, f/2.43

- lens: US8922909B2/embodiment-6
- source: US8922909B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.43
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.79 mm at f/2.43, with a
half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 2.296 | 0.369 | 1.544 / 55.9 | element 1, asphere |
| 3 | -22.85 | 0.015 | air | asphere |
| 4 | 1.673 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.138 | 0.352 | air | asphere |
| 6 | 32.76 | 0.523 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.516 | 0.583 | air | asphere |
| 8 | -0.58 | 0.326 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.061 | 0.03 | air | asphere |
| 10 | 1.255 | 1.105 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.695 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.635 | 5.9321E-03 | -8.2136E-03 | 1.2927E-02 | -8.7402E-02 | 2.0052E-01 | -1.7285E-01 | 9.495E-06 |
| 3 | 99 | 8.1276E-02 | 3.5592E-02 | -6.1733E-02 | -2.3238E-01 | 3.0589E-01 | -9.22E-02 | 9.924E-06 |
| 4 | -10.833 | 9.3298E-02 | -2.2318E-02 | -9.0064E-02 | 5.9638E-03 | -2.3832E-02 | -7.6091E-02 | 1.1385E-01 |
| 5 | -5.0808 | 7.751E-02 | 1.4119E-02 | -4.1802E-01 | 1.5187E+00 | -2.9333E+00 | 2.7144E+00 | -9.5604E-01 |
| 6 | 99 | -5.4548E-02 | -4.269E-03 | -1.9518E-02 | -2.5664E-03 | -8.9097E-03 | 3.0856E-01 | -2.1561E-01 |
| 7 | 3.5317 | 1.3753E-02 | -1.6163E-01 | 4.3468E-01 | -6.8355E-01 | 6.1773E-01 | -2.3532E-01 | 4.527E-02 |
| 8 | -3.3743 | -2.4349E-01 | 2.4358E-01 | -2.0294E-02 | -3.7686E-02 | 3.0533E-03 | 2.0505E-02 | -1.137E-02 |
| 9 | -0.78765 | 8.84E-02 | 2.2706E-03 | 3.4706E-02 | -6.4866E-04 | -4.3675E-03 | -1.7224E-03 | 7.4275E-04 |
| 10 | -13.049 | -1.0402E-01 | 5.372E-02 | -3.0916E-02 | 1.0491E-02 | -1.6075E-03 | 8.1215E-05 | 1.1731E-06 |
| 11 | -12.105 | -5.2856E-02 | 1.3679E-02 | -4.1391E-03 | 5.5842E-04 | 1.093E-05 | -1.1296E-05 | 7.765E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.85 | mm | 0.0308 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.75 | mm | 0.054 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.32 | mm | 0.0346 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.71 | mm | 0.0217 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
