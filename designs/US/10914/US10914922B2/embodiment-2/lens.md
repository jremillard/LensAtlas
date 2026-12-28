# Miniature camera lens, 6 elements, 3.986 mm, f/2.2

- lens: US10914922B2/embodiment-2
- source: US10914922B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.986
- f_number: 2.2
- half_field_deg: 44.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.986 mm at f/2.2, with a half field of
44.12 degrees.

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
- Half field: 44.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 2.401 | 0.35 | 1.618 / 63.4 | 1 in the patent, element 1, asphere |
| 3 | 8.148 | 0.035 | air | 2 in the patent, asphere |
| 4 | 2.381 | 0.23 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 1.916 | 0.419 | air | 4 in the patent, asphere |
| 6 | -28.76 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 9.975 | 0.05 | air | 6 in the patent, asphere |
| 8 | 8.022 | 0.631 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -5.546 | 0.755 | air | 8 in the patent, asphere |
| 10 | -149.172 | 0.501 | 1.7292 / 54.68 | 9 in the patent, element 5, asphere |
| 11 | -2.584 | 0.828 | air | 10 in the patent, asphere |
| 12 | -1.741 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.719 | 0.163 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.084358 | 2.1908E-02 | -6.4758E-03 | 2.2827E-02 | 7.1056E-03 | -1.8872E-02 | 1.4158E-02 | 0 |
| 3 | -150 | 4.7857E-02 | -1.3286E-02 | 2.9717E-02 | 2.5613E-02 | -2.3548E-02 | -4.2894E-02 | 4.5061E-02 |
| 4 | 0.8153 | -7.084E-02 | 2.2283E-02 | 2.0588E-02 | -1.86E-02 | -1.7239E-02 | 3.404E-03 | 3.4951E-03 |
| 5 | 0 | -7.5161E-02 | 6.1463E-03 | 1.1653E-02 | -9.1235E-03 | -1.3919E-02 | 1.3347E-03 | 6.8039E-04 |
| 6 | 0 | -6.3868E-02 | -2.4792E-02 | 5.0794E-03 | -8.3415E-03 | -8.2229E-03 | 8.6403E-04 | 6.7131E-03 |
| 7 | 58.197 | -8.1955E-02 | 2.3158E-02 | 4.1166E-03 | -1.2775E-02 | 6.5132E-03 | -7.0921E-04 | 0 |
| 8 | 4.0894 | -7.6418E-02 | 3.9397E-02 | -3.5529E-03 | -1.0688E-03 | 6.4749E-04 | -1.9402E-04 | 1.1704E-04 |
| 9 | -16.832 | -6.5499E-02 | -4.2081E-03 | -3.8288E-03 | 4.2274E-03 | -1.4773E-03 | 4.9061E-05 | 3.8801E-04 |
| 10 | 0 | -1.1271E-02 | 3.9206E-03 | -2.9235E-03 | 2.0538E-04 | 6.4766E-06 | 1.2092E-05 | -2.1653E-06 |
| 11 | -0.43563 | 2.3086E-02 | 6.5648E-03 | -2.1121E-03 | 2.3055E-04 | -5.659E-06 | -5.3689E-07 | -7.7614E-09 |
| 12 | -3.3122 | -3.1924E-02 | 7.0738E-03 | 9.4302E-05 | -6.9298E-05 | -5.8534E-06 | 1.4023E-06 | -5.608E-08 |
| 13 | 3.4804 | -2.8672E-02 | 3.2162E-03 | -2.4509E-04 | 5.6793E-06 | -4.6483E-06 | 8.0714E-07 | -4.2366E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.986 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
