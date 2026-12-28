# Miniature camera lens, 4 elements, 2.658 mm, f/2.2

- lens: US9632286B2/embodiment-10
- source: US9632286B2
- example: Embodiment 10, TABLE-US-00035 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.658
- f_number: 2.2
- half_field_deg: 40.17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.658 mm at
f/2.2, with a half field of 40.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1736 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11273 | air | stop |
| 2 | 1.4825 | 0.59199 | 1.544 / 56.09 | element 1, asphere |
| 3 | -24.67361 | 0.09375 | air | asphere |
| 4 | 38 | 0.23375 | 1.642 / 22.46 | element 2, asphere |
| 5 | 3.64725 | 0.31066 | air | asphere |
| 6 | -1.59368 | 0.34871 | 1.544 / 56.09 | element 3, asphere |
| 7 | -1.03902 | 0.19246 | air | asphere |
| 8 | 1.43844 | 0.52094 | 1.544 / 56.09 | element 4, asphere |
| 9 | 0.90284 | 0.22524 | air | asphere |
| 10 | infinity | 0.22 | 1.517 / 64.13 |  |
| 11 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -29.88492 | 8.918904E-01 | -2.955649E+00 | 5.684308E+00 | -4.948103E+00 | 0 | 0 | 0 |
| 3 | 0 | -3.202807E-01 | -2.573616E-02 | -2.466543E+00 | 1.074251E+01 | -1.173838E+01 | 0 | 0 |
| 4 | 0 | -2.814745E-01 | -1.284325E+00 | 2.343872E+00 | 2.762574E+00 | -3.529586E+00 | -3.22092E+00 | 0 |
| 5 | -0.191248 | 6.86796E-02 | -7.508017E-01 | 1.321314E+00 | -4.595466E-01 | -5.446124E-01 | 2.192041E-01 | 0 |
| 6 | 0 | 5.266193E-01 | -1.438232E+00 | 4.758004E+00 | -9.612162E+00 | 1.098041E+01 | -5.464336E+00 | 0 |
| 7 | -4.777153 | -6.141935E-01 | 1.545654E+00 | -3.122187E+00 | 6.39436E+00 | -1.034759E+01 | 1.543155E+01 | -1.604377E+01 |
| 8 | 0 | -9.368625E-01 | 1.053001E+00 | -1.016081E+00 | 5.876194E-01 | -1.644666E-01 | 5.171928E-02 | -6.062325E-02 |
| 9 | -3.628721 | -4.053027E-01 | 4.311567E-01 | -3.13452E-01 | 1.078535E-01 | 8.585757E-03 | -2.134276E-02 | 6.928467E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 8.55513E+00 | -1.719097E+00 |
| 8 | 3.384185E-02 | -6.369034E-03 |
| 9 | -7.665717E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.658 | mm | 0.0106 | printed | TABLE-US-00035 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.583 | mm | 0.0207 | printed | TABLE-US-00035 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.246 | mm | 0.05 | printed | TABLE-US-00035 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.475 | mm | 0.0358 | printed | TABLE-US-00035 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.766 | mm | 0.0541 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -6.301): patent's f2 is at the 555 nm reference
  wavelength, indices are d-line.
