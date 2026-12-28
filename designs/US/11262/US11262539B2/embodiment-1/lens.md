# Miniature camera lens, 6 elements, 4.282 mm, f/2

- lens: US11262539B2/embodiment-1
- source: US11262539B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.282
- f_number: 2
- half_field_deg: 39.36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.282 mm at f/2, with a half field of
39.36 degrees.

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
- Half field: 39.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.251 | air | stop in the patent, stop |
| 2 | 1.977 | 0.363 | 1.605 / 69.05 | 1 in the patent, element 1, asphere |
| 3 | 4.086 | 0.094 | air | 2 in the patent, asphere |
| 4 | 4.445 | 0.555 | 1.707 / 31.88 | 3 in the patent, element 2, asphere |
| 5 | 14.699 | 0.044 | air | 4 in the patent, asphere |
| 6 | 5.404 | 0.205 | 1.65 / 21 | 5 in the patent, element 3, asphere |
| 7 | 2.464 | 0.276 | air | 6 in the patent, asphere |
| 8 | 11.691 | 0.436 | 1.708 / 69.05 | 7 in the patent, element 4, asphere |
| 9 | -12.683 | 0.486 | air | 8 in the patent, asphere |
| 10 | -3.567 | 0.432 | 1.626 / 27.37 | 9 in the patent, element 5, asphere |
| 11 | -10.666 | 0.119 | air | 10 in the patent, asphere |
| 12 | 1.778 | 0.951 | 1.507 / 45.14 | 11 in the patent, element 6, asphere |
| 13 | 1.555 | 0.495 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.49 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.13912 | -1.1569096E-02 | -3.787237E-03 | -1.6631967E-02 | 1.2443493E-02 | -9.888516E-03 | 5.31422E-03 | -1.529277E-03 |
| 3 | 8.4553 | -1.8679839E-02 | -4.6371408E-02 | 3.4598309E-02 | 4.581163E-03 | -1.2674806E-02 | 4.30814E-03 | -1.807996E-03 |
| 4 | 2.927 | 1.7686643E-02 | -2.9289191E-02 | 1.0354636E-02 | 4.2125196E-02 | -2.59473E-02 | -1.077778E-03 | 1.645505E-03 |
| 5 | -277.58 | -2.6280445E-02 | 1.6633688E-02 | -1.3284521E-01 | 7.1368906E-02 | 1.5611209E-02 | -1.3207632E-02 | 1.027704E-03 |
| 6 | -3.0527 | -1.3095673E-01 | 3.90851E-03 | -3.9897373E-02 | -3.4038655E-02 | 8.6871516E-02 | -3.1992151E-02 | 2.25597E-03 |
| 7 | -6.9208 | -1.3030091E-02 | 4.4621342E-02 | -1.1960826E-01 | 1.9489463E-01 | -1.303988E-01 | 3.2261613E-02 | 1.868773E-03 |
| 8 | -31.737 | 1.11168E-04 | -2.2863387E-02 | 6.5687533E-02 | -5.5170634E-02 | -1.185312E-03 | 2.5309878E-02 | -1.0395853E-02 |
| 9 | -183.42 | 6.59308E-04 | -7.4181654E-02 | 1.2328766E-01 | -9.9668441E-02 | 4.1237358E-02 | -6.523146E-03 | -2.47202E-05 |
| 10 | -41.28 | 1.3040753E-01 | -2.8305455E-01 | 3.9408147E-01 | -4.3867579E-01 | 3.0486551E-01 | -1.1607974E-01 | 1.7873751E-02 |
| 11 | -30.771 | -8.94736E-02 | 2.1112252E-01 | -2.6296064E-01 | 1.7446493E-01 | -6.517873E-02 | 1.27E-02 | -9.94E-04 |
| 12 | -18.146 | -8.94736E-02 | 3.1108976E-02 | -3.215673E-03 | 2.32345E-05 | 4.13E-05 | 1.88E-06 | -1.01E-06 |
| 13 | -6.2607 | -1.3698098E-01 | 1.538592E-02 | -2.679413E-03 | 1.87605E-04 | 2.97E-06 | -6.76E-07 | -1.46E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.282 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.36 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
