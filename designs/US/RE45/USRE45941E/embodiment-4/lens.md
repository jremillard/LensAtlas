# Miniature camera lens, 5 elements, 5.187 mm, f/2.7

- lens: USRE45941E/embodiment-4
- source: USRE45941E
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.187
- f_number: 2.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens for solid-state
image pickup element". It has 5 elements and 10 aspheric surfaces. The focal length is 5.187 mm at
f/2.7.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.119 | 0.626 | 1.5441 / 56 | element 1, stop, asphere |
| 2 | -11.544 | 0.208 | air | asphere |
| 3 | -3.147 | 0.298 | 1.585 / 30 | element 2, asphere |
| 4 | 9.796 | 0.373 | air | asphere |
| 5 | 2.701 | 0.428 | 1.5441 / 56 | element 3, asphere |
| 6 | 3.842 | 0.837 | air | asphere |
| 7 | -2.253 | 0.75 | 1.5247 / 56.26 | element 4, asphere |
| 8 | -1.467 | 0.401 | air | asphere |
| 9 | 1.656 | 0.587 | 1.5247 / 56.26 | element 5, asphere |
| 10 | 0.981 | 0.874 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.742 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.177 | -7.51E-03 | 1.743E-03 | -1.246E-02 | 5.493E-03 | -8.377E-03 | 4.978E-03 | -3.5E-03 |
| 2 | 0 | 2.507E-02 | -1.481E-02 | -1.129E-02 | -1.181E-02 | 3.172E-03 | 0 | 0 |
| 3 | -5.094 | 1.526E-01 | -1.113E-01 | 5.074E-02 | -1.533E-02 | -1.395E-02 | 1.133E-02 | 0 |
| 4 | 0 | 9.71E-02 | -4.05E-02 | 1.124E-02 | 1.365E-02 | -1.474E-02 | 5.407E-03 | 0 |
| 5 | -11.168 | -3.599E-02 | -8.738E-03 | -4.179E-03 | 2.048E-03 | 0 | 0 | 0 |
| 6 | 0.129 | -4.051E-02 | -4.801E-03 | -6.52E-04 | 5.65E-04 | 0 | 0 | 0 |
| 7 | -0.654 | 6.564E-02 | -4.702E-02 | 2.607E-02 | -7.359E-03 | 8.648E-04 | 0 | 0 |
| 8 | -0.694 | 3.49E-02 | -3.356E-03 | -1.098E-03 | 1.296E-03 | -1.421E-04 | 0 | 0 |
| 9 | -10.501 | -7.077E-02 | 1.589E-02 | -1.963E-03 | 4.145E-05 | 2.045E-05 | -1.557E-06 | -2.866E-09 |
| 10 | -4.578 | -5.003E-02 | 1.088E-02 | -1.968E-03 | 2.477E-04 | -2.068E-05 | 9.622E-07 | -1.548E-08 |
| 12 | 0.003172 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.187 | mm | 0.0207 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.344 | mm | 0.0268 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.033 | mm | 0.0483 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
