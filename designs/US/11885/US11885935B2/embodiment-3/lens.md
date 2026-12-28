# Miniature camera lens, 8 elements, 6.065 mm, f/2.4

- lens: US11885935B2/embodiment-3
- source: US11885935B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.065
- f_number: 2.4
- half_field_deg: 22.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 6.065 mm at f/2.4, with a
half field of 22.16 degrees.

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
- Half field: 22.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.551 | air | stop in the patent, stop |
| 2 | 1.692 | 0.757 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 10.12 | 0.053 | air | 2 in the patent, asphere |
| 4 | 7.427 | 0.27 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 13.285 | 0.089 | air | 4 in the patent, asphere |
| 6 | 15.791 | 0.22 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 2.73 | 0.403 | air | 6 in the patent, asphere |
| 8 | 8.826 | 0.409 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 12.302 | 0.588 | air | 8 in the patent, asphere |
| 10 | -15.67 | 0.34 | 1.64 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | -9.454 | 0.056 | air | 10 in the patent, asphere |
| 12 | -12.086 | 0.462 | 1.64 / 23.54 | 11 in the patent, element 6, asphere |
| 13 | -9.733 | 0.758 | air | 12 in the patent, asphere |
| 14 | -32.615 | 0.25 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 3.491 | 0.199 | air | 14 in the patent, asphere |
| 16 | -38.738 | 0.5 | 1.64 / 23.54 | 15 in the patent, element 8, asphere |
| 17 | -33.895 | 0.307 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.179 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10832 | 4.6721E-03 | -2.3658E-03 | 1.0472E-02 | -1.0745E-02 | 5.3153E-03 | 8.7824E-05 | -5.4758E-04 |
| 3 | 2.3455 | -6.4322E-03 | -4.4569E-03 | -6.0839E-04 | -2.1122E-04 | 2.1323E-05 | 1.4967E-04 | 1.3038E-04 |
| 4 | -15.151 | -8.8048E-03 | -6.7679E-03 | -4.0661E-03 | 9.5069E-04 | 1.8903E-03 | 8.8455E-04 | 6.0809E-05 |
| 5 | -477.97 | -3.7999E-02 | 1.2523E-02 | 2.1154E-01 | -3.4542E-01 | 2.2833E-01 | -6.1332E-02 | 6.7264E-03 |
| 6 | -980.28 | -1.0743E-01 | 2.0128E-01 | 1.4788E-01 | -5.4951E-01 | 4.7514E-01 | -1.6874E-01 | 1.9768E-02 |
| 7 | -2.0601 | -6.8611E-02 | 3.0259E-01 | -9.7176E-02 | -1.2388E-01 | 1.0264E-01 | 4.949E-03 | -1.5912E-02 |
| 8 | -100.9 | -3.0941E-02 | 7.604E-02 | 1.3322E-01 | -2.2685E-01 | 1.5168E-01 | -4.305E-02 | 1.3062E-03 |
| 9 | -135.38 | -4.3526E-02 | 5.7561E-02 | 7.1548E-02 | -1.3594E-01 | 8.8121E-02 | -1.5452E-02 | -5.7438E-03 |
| 10 | 31.448 | -5.7386E-02 | 3.7154E-03 | -1.4087E-02 | 3.1113E-03 | -3.1169E-03 | -5.6947E-03 | 3.5128E-03 |
| 11 | 23.915 | -1.0332E-02 | -1.4246E-02 | 2.8886E-03 | -3.6339E-03 | -5.6199E-04 | 6.4407E-04 | 5.3771E-04 |
| 12 | 63.557 | -2.309E-02 | 5.6772E-03 | -6.7645E-04 | 2.1137E-03 | 4.1414E-04 | 9.303E-05 | -1.1399E-04 |
| 13 | 32.505 | -4.3545E-02 | 7.9599E-03 | 3.2929E-03 | -8.6038E-04 | 9.1487E-05 | 7.4878E-05 | -2.386E-05 |
| 14 | -489.01 | -1.5748E-01 | -3.2886E-02 | 7.5919E-02 | -3.4804E-02 | 3.1006E-03 | 1.587E-03 | -2.8653E-04 |
| 15 | 0.035165 | -1.7411E-01 | 2.8499E-02 | 3.1525E-02 | -2.7141E-02 | 8.8888E-03 | -1.3787E-03 | 8.6404E-05 |
| 16 | 264.85 | -9.8923E-02 | 9.41E-02 | -4.9359E-02 | 1.3962E-02 | -2.3215E-03 | 2.2556E-04 | -9.6612E-06 |
| 17 | 121.04 | -9.0135E-02 | 7.0602E-02 | -3.1692E-02 | 8.0365E-03 | -1.1809E-03 | 9.0904E-05 | -2.4819E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.065 | mm | 0.0243 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.16 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
