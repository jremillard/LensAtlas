# Miniature camera lens, 6 elements, 4.039 mm, f/2.2

- lens: US10466446B2/embodiment-2
- source: US10466446B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.039
- f_number: 2.2
- half_field_deg: 44.17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.039 mm at f/2.2, with a half field of
44.17 degrees.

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
- Half field: 44.175 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.054 | 0.412 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.024 | 0.04 | air | 2 in the patent, asphere |
| 4 | 3.487 | 0.221 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 3.092 | 0.329 | air | 4 in the patent, asphere |
| 6 | -4.433 | 0.223 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -13.849 | 0.113 | air | 6 in the patent, asphere |
| 8 | 9.088 | 0.4 | 1.713 / 53.87 | 7 in the patent, element 4, asphere |
| 9 | -27.613 | 0.781 | air | 8 in the patent, asphere |
| 10 | 26.572 | 0.741 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.673 | 0.692 | air | 10 in the patent, asphere |
| 12 | -1.772 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.139 | 0.249 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.25517 | 3.4877E-03 | -4.3937E-04 | -1.7585E-02 | 1.6391E-02 | 2.2496E-03 | -9.6723E-03 | 2.7089E-03 |
| 3 | -96.801 | -7.0791E-03 | -9.6623E-03 | 1.8783E-02 | 9.0764E-03 | -1.4087E-03 | -1.2892E-02 | 4.3936E-03 |
| 4 | -10.864 | -3.4277E-02 | -5.7779E-03 | 3.1824E-02 | 1.6404E-02 | -6.8337E-03 | -9.8039E-03 | 1.216E-03 |
| 5 | 0.14758 | -4.6549E-02 | -3.2133E-02 | 1.0791E-02 | 1.3104E-02 | -6.2455E-04 | -5.5032E-03 | 1.4399E-03 |
| 6 | 13.782 | 1.1029E-03 | -5.3422E-03 | -3.5254E-03 | 2.1903E-03 | -2.8729E-03 | -3.6297E-04 | 1.1071E-02 |
| 7 | 78.327 | -2.7705E-02 | 5.7316E-02 | 1.1517E-02 | -1.4369E-02 | 4.1084E-03 | -4.1403E-03 | 2.4027E-03 |
| 8 | 0.55895 | -1.0071E-01 | 3.865E-02 | 1.5312E-03 | -6.5031E-04 | 2.3472E-05 | -3.5705E-04 | -6.5271E-05 |
| 9 | 68.222 | -6.6188E-02 | 4.5664E-03 | -5.7238E-03 | 4.2632E-03 | -1.3223E-05 | -2.1961E-04 | 1.2892E-04 |
| 10 | 5.5077 | -3.5705E-02 | 1.1888E-02 | -3.1735E-03 | -6.0866E-05 | 4.9143E-05 | 2.6714E-05 | -4.278E-06 |
| 11 | -0.62778 | 2.7688E-02 | 5.9196E-03 | -6.5135E-04 | 2.4229E-04 | -3.5789E-05 | -6.2576E-06 | 1.0894E-06 |
| 12 | -3.515 | -2.2866E-02 | 5.7959E-03 | 1.3271E-04 | -6.7296E-05 | -5.7046E-06 | 1.5452E-06 | -7.4818E-08 |
| 13 | 0.41494 | -3.4605E-02 | 3.1382E-03 | -1.6027E-04 | 9.4204E-06 | -5.8476E-06 | 8.3031E-07 | -3.4333E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.039 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.175 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
