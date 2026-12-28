# Miniature camera lens, 7 elements, 7.13 mm, f/1.8

- lens: US9448386B2/example-6
- source: US9448386B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.13
- f_number: 1.8
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.13 mm at f/1.8, with a half field of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.597 | 1.224 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 35.317 | 0.065 | air | stop, asphere |
| 3 | 9.798 | 0.314 | 1.6355 / 24 | element 2, asphere |
| 4 | 4.606 | 0.079 | air | asphere |
| 5 | 6.48 | 0.608 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 26.388 | 0.932 | air | asphere |
| 7 | -3.825 | 0.433 | 1.6355 / 24 | element 4, asphere |
| 8 | -4.241 | 0.05 | air | asphere |
| 9 | 31.262 | 0.996 | 1.6355 / 24 | element 5, asphere |
| 10 | 19.771 | 0.345 | air | asphere |
| 11 | 4.466 | 1.042 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 5.654 | 0.641 | air | asphere |
| 13 | 6.499 | 1.465 | 1.6355 / 24 | element 7, asphere |
| 14 | 3.706 | 0.44 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.522E-03 | 1.099E-04 | -1.485E-04 | -2.443E-06 | -4.628E-07 | -5.002E-08 | 6.29E-09 |
| 2 | 0 | 1.27E-02 | -1.462E-02 | 5.167E-03 | -9.139E-04 | 5.237E-05 | 5.812E-06 | -7.369E-07 |
| 3 | 0 | 1.492E-02 | -2.053E-02 | 7.421E-03 | -1.297E-03 | 9.67E-05 | 1.396E-06 | -6.286E-07 |
| 4 | 0 | 5.576E-03 | -1.267E-02 | 3.43E-03 | -3.536E-04 | 6.974E-07 | -6.692E-07 | 1.037E-07 |
| 5 | 0 | 5.354E-03 | -3.869E-03 | 1.361E-03 | -1.203E-04 | -9.243E-08 | 9.064E-07 | -8.594E-08 |
| 6 | 0 | -2.753E-03 | 7.228E-04 | 9.74E-04 | -3.408E-04 | 2.629E-05 | 4.9E-06 | -9.518E-07 |
| 7 | 0 | -1.254E-02 | 1.885E-03 | 1.201E-05 | -2.526E-05 | -1.356E-05 | 1.46E-06 | 2.92E-07 |
| 8 | 0 | -1.071E-02 | 2.269E-03 | 9.876E-06 | 8.8E-06 | -5.499E-07 | -1.706E-06 | 7.008E-07 |
| 9 | 0 | -4.373E-03 | -4.92E-04 | 2.796E-05 | -7.886E-06 | -4.923E-08 | 1.211E-07 | -2.476E-08 |
| 10 | 0 | -7.245E-03 | -1.221E-04 | 6.054E-05 | -3.833E-06 | 2.039E-07 | -2.213E-09 | -1.144E-09 |
| 11 | 0 | -1.069E-02 | -2.733E-06 | 2.429E-06 | 5.305E-07 | -4.447E-09 | 4.514E-10 | -8.823E-11 |
| 12 | 0 | -5.109E-03 | -3.704E-04 | 3.505E-05 | -1.697E-06 | 3.443E-08 | 1.225E-10 | -1.46E-11 |
| 13 | 0 | -2.099E-02 | 1.372E-03 | -3.298E-05 | -1.749E-08 | 5.423E-09 | 1.878E-11 | 2.471E-12 |
| 14 | -5.732 | -8.088E-03 | 4.53E-04 | -1.67E-05 | 3.003E-07 | 1.169E-08 | -6.728E-10 | 8.694E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.13 | mm | 0.0285 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
