# Wide-angle lens, 5 elements, 3.031 mm, f/1.6

- lens: US9678304B2/embodiment-6
- source: US9678304B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.031
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.031 mm at f/1.6, with a
half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.41204 | 0.536743 | 1.565 / 54.5 | element 1, asphere |
| 2 | 5.64356 | 0.330322 | air | asphere |
| 3 | infinity | 0.092045 | air | stop |
| 4 | -7.47408 | 0.339509 | 1.565 / 58 | element 2, asphere |
| 5 | -8.75086 | 0.094158 | air | asphere |
| 6 | 5.48539 | 0.479448 | 1.565 / 58 | element 3, asphere |
| 7 | 57.85689 | 0.171538 | air | asphere |
| 8 | -2.6889 | 1.609274 | 1.565 / 58 | element 4, asphere |
| 9 | -1.11465 | 0.05 | air | asphere |
| 10 | 1.70539 | 0.6243 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.83871 | 0.8 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.296081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.097518 | 2.18798E-02 | 1.95721E-02 | -3.18822E-02 | 2.92619E-02 | -1.39023E-02 | 2.24076E-03 |
| 2 | 15.032437 | 1.24361E-03 | -3.31152E-02 | 4.18387E-02 | -4.95891E-02 | 2.6127E-02 | -5.44577E-03 |
| 4 | 23.683362 | -4.19787E-02 | 2.15481E-02 | -4.12985E-02 | 6.40815E-02 | -1.01744E-01 | 4.69041E-02 |
| 5 | -41.499327 | -2.10756E-01 | 1.24737E-01 | -4.99762E-02 | -3.21162E-03 | -1.71623E-02 | -3.2613E-03 |
| 6 | 2.148233 | -2.41128E-01 | 4.91267E-02 | -4.92405E-02 | -6.31572E-02 | 1.77265E-01 | -1.53083E-01 |
| 7 | -50 | -2.02558E-02 | -9.78033E-02 | 5.04992E-03 | 2.05081E-02 | -1.29415E-02 | 1.76905E-03 |
| 8 | -1.412699 | 2.34685E-02 | -2.16672E-02 | -7.63068E-02 | 3.09847E-02 | 1.79622E-02 | -8.18674E-03 |
| 9 | -1.313853 | 2.18845E-02 | -9.9243E-03 | -4.75531E-03 | 9.11893E-04 | 6.15568E-04 | -1.44759E-04 |
| 10 | -13.468433 | -8.35862E-03 | -8.87953E-03 | 2.3989E-03 | -3.56695E-04 | 2.19189E-05 | 2.91555E-09 |
| 11 | -4.103188 | -2.37305E-02 | 3.46142E-03 | -3.72557E-04 | 7.79646E-06 | 1.22107E-06 | -5.96751E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.0314 | mm | 0.0121 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.0095 | mm | 0.0561 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.6566 | mm | 0.0853 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.45229 | mm | 0.0196 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.52251 | mm | 0.0282 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
