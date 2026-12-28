# Miniature camera lens, 4 elements, 1.989 mm, f/2

- lens: US9817211B2/embodiment-2
- source: US9817211B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.989
- f_number: 2
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens system with a
wide field of view". It has 4 elements and 8 aspheric surfaces. The focal length is 1.989 mm at f/2,
with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 0 | air | stop |
| 3 | 2.47 | 0.529 | 1.535 / 56 | element 1, asphere |
| 4 | -1.758 | 0.244 | air | asphere |
| 5 | -0.995 | 0.245 | 1.634 / 23.9 | element 2, asphere |
| 6 | -1.986 | 0.082 | air | asphere |
| 7 | -1.526 | 0.53 | 1.535 / 56 | element 3, asphere |
| 8 | -0.76 | 0.03 | air | asphere |
| 9 | 1.137 | 0.474 | 1.634 / 23.9 | element 4, asphere |
| 10 | 0.686 | 0.796 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.167 |  |
| 12 | infinity | 0.061 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -22.925 | -3.06E-03 | -5.8881E-01 | -1.2657E-01 | -6.7867E+00 | 3.6137E+01 | -7.8194E+01 |
| 4 | 3.1307 | -4.4E-01 | 4.7018E-01 | -3.1337E+00 | 9.9512E+00 | -1.523E+01 | 6.6926E+00 |
| 5 | -0.41132 | -8.835E-01 | 1.1033E+00 | 2.5711E+00 | -7.6703E+00 | 9.3442E+00 | -3.1733E+00 |
| 6 | 2.062 | -4.595E-02 | 1.1127E-02 | 1.7646E-02 | -2.291E-02 | -1.317E-02 | 3.0368E-01 |
| 7 | -2.1297 | 1.0452E+00 | -2.8541E+00 | 4.9397E+00 | -6.4412E+00 | 5.4974E+00 | -1.9679E+00 |
| 8 | -2.1956 | 5.7103E-02 | -5.064E-01 | 1.8558E+00 | -3.4158E+00 | 3.1666E+00 | -1.0665E+00 |
| 9 | -0.99468 | -4.9041E-01 | 1.1823E-01 | 1.6698E-01 | -3.6301E-01 | 3.0289E-01 | -1.0536E-01 |
| 10 | -3.6855 | -1.9635E-01 | 9.7398E-02 | -3.959E-02 | 1.106E-02 | -2.9E-03 | 3.95E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.989 | mm | 0.00796 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.001 | mm | 0.016 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.446 | mm | 0.0276 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.598 | mm | 0.0368 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -3.47884): the printed focal length is evidently
  computed at a green reference wavelength (555 nm) while the table's indices are d-line values;
  shifting n of this high-dispersion lens reproduces it.
