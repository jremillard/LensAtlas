# Miniature camera lens, 5 elements, 5.075 mm, f/2.8

- lens: US10690889B2/embodiment-5
- source: US10690889B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.075
- f_number: 2.8
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 5.075 mm at
f/2.8, with a half field of 24 degrees.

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
- Half field: 23.9982 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.227 | air | stop |
| 2 | 1.481535184 | 0.825 | 1.5441 / 56.0637 | element 1, asphere |
| 3 | -5.590981562 | 0.103 | air | asphere |
| 4 | -5.172370453 | 0.364 | 1.66099 / 20.3809 | element 2, asphere |
| 5 | 8.511486662 | 0.19 | air | asphere |
| 6 | 67.48009847 | 0.35 | 1.5441 / 56.0637 | element 3, asphere |
| 7 | 2.414208529 | 0.173 | air | asphere |
| 8 | 3.479444223 | 0.382 | 1.66099 / 20.3809 | element 4, asphere |
| 9 | 9.647978379 | 1.061 | air | asphere |
| 10 | -2.80016174 | 0.35 | 1.5441 / 56.0635 | element 5, asphere |
| 11 | 11.96580347 | 0.102 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.13 |  |
| 13 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.544099 | 1.469074E-01 | -1.75147E-01 | 1.548421E-01 | -1.700875E-01 | -9.927132E-02 | 2.13274E-01 | -1.192011E-01 |
| 3 | -42.36044 | -4.621228E-01 | 1.06852E+00 | -1.849906E+00 | 1.929632E+00 | -1.292212E+00 | 5.287965E-01 | -1.119778E-01 |
| 4 | 12.736 | -4.947922E-01 | 2.064619E+00 | -3.350968E+00 | 2.619946E+00 | -4.162402E-02 | -1.181467E+00 | 5.116125E-01 |
| 5 | -90 | -3.624468E-01 | 2.132287E+00 | -3.470892E+00 | 3.811505E+00 | -4.879754E+00 | 8.010917E+00 | -5.434285E+00 |
| 6 | 85.90403 | -4.979071E-01 | 2.096679E+00 | -3.924688E+00 | 4.558622E+00 | -6.087872E+00 | 8.918876E+00 | -5.762584E+00 |
| 7 | -5.153701 | -3.668933E-01 | 1.536464E+00 | -1.692115E+00 | -2.007623E+00 | 7.500066E+00 | -7.666323E+00 | 2.711369E+00 |
| 8 | 9.659187 | -3.239472E-01 | 4.576625E-01 | 4.475251E-01 | -2.370532E+00 | 3.15452E+00 | -1.813514E+00 | 3.322183E-01 |
| 9 | -68.19067 | -7.502929E-02 | -3.885037E-02 | 8.460729E-01 | -1.790492E+00 | 1.901222E+00 | -1.048485E+00 | 2.329349E-01 |
| 10 | -34.29406 | -3.533548E-01 | 8.503679E-03 | 3.904789E-01 | -3.991238E-01 | 1.92989E-01 | -4.710941E-02 | 4.645172E-03 |
| 11 | -83.56338 | -2.177429E-01 | 1.358018E-02 | 1.108118E-01 | -9.408032E-02 | 3.802233E-02 | -8.237371E-03 | 7.701686E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.0749 | mm | 0.0203 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.23773 | mm | 0.0179 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.77414 | mm | 0.0382 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.5955 | mm | 0.0368 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.96414 | mm | 0.0637 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.12244 | mm | 0.033 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -4.81635), `f_element4` (calculated 8.03519): focal
  lengths are computed at the patent's 555 nm reference wavelength, the table indices are d-line; at
  the 555 nm index the element gives the printed value.
