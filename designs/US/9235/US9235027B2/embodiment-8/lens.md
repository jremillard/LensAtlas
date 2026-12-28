# Miniature camera lens, 6 elements, 3.69 mm, f/2.2

- lens: US9235027B2/embodiment-8
- source: US9235027B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 2.2
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.69 mm at f/2.2, with a
half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.26 | air | stop |
| 2 | 1.512 | 0.477 | 1.55 / 56 | element 1, asphere |
| 3 | 7.587 | 0.089 | air | asphere |
| 4 | 2.377 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.456 | 0.35 | air | asphere |
| 6 | -58.133 | 0.555 | 1.55 / 56 | element 3, asphere |
| 7 | -2.638 | 0.28 | air | asphere |
| 8 | -0.787 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.098 | 0.03 | air | asphere |
| 10 | 1.54 | 0.415 | 1.55 / 56 | element 5, asphere |
| 11 | 4.338 | 0.29 | air | asphere |
| 12 | -4.685 | 0.504 | 1.535 / 55.7 | element 6, asphere |
| 13 | 4.041 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.055914 | 9.3012E-03 | 3.0382E-02 | -4.1783E-02 | 5.9125E-02 | -1.7197E-02 | 1.1168E-02 | -1.454E-02 |
| 3 | 2.0874 | -1.2608E-01 | 3.076E-01 | -3.8206E-01 | 2.5566E-01 | -6.9E-02 | -1.2319E-02 | -2.5712E-02 |
| 4 | -24.848 | -1.1685E-01 | 1.9211E-01 | -1.7697E-01 | 2.0806E-02 | -1.9295E-02 | 1.3205E-02 | -3.8172E-02 |
| 5 | -4.6249 | -4.4367E-02 | 2.1646E-01 | -1.2569E-01 | 8.419E-03 | 1.3115E-02 | 1.2717E-02 | 1.3495E-02 |
| 6 | -1 | -8.3827E-02 | 3.864E-02 | -8.0143E-02 | 1.0282E-01 | -1.3831E-02 | 4.4641E-02 | -2.8123E-02 |
| 7 | 3.5337 | -5.2403E-02 | 9.2661E-02 | -1.9421E-01 | 3.2262E-01 | -3.1996E-01 | 1.9672E-01 | -4.5687E-02 |
| 8 | -3.2535 | -1.0814E-02 | 3.2529E-02 | 1.3923E-02 | -5.7565E-03 | -1.7557E-04 | -8.5839E-04 | -3.101E-04 |
| 9 | -1.0392 | 1.0137E-01 | -1.392E-02 | 2.4374E-02 | -6.8419E-03 | -7.9766E-04 | -4.373E-05 | 0 |
| 10 | -11.464 | -3.1221E-03 | -1.7165E-01 | 1.496E-01 | -8.2533E-02 | 2.491E-02 | -3.6516E-03 | 2.4794E-04 |
| 11 | -2.9962 | 7.8925E-03 | -1.5809E-01 | 1.1128E-01 | -4.5112E-02 | 1.2252E-02 | -1.932E-03 | 1.2224E-04 |
| 12 | 1.3779 | -1.0821E-02 | -7.9059E-02 | 7.6862E-02 | -2.8229E-02 | 5.2171E-03 | -4.8028E-04 | 1.7147E-05 |
| 13 | -1 | -8.2669E-02 | -1.4811E-02 | 3.1772E-02 | -1.4846E-02 | 3.2595E-03 | -3.4252E-04 | 1.3832E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.51 | mm | 0.0521 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.01 | mm | 0.0401 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7 | mm | 0.056 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.12 | mm | 0.033 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.98 | mm | 0.0318 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
