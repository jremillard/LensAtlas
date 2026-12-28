# Miniature camera lens, 7 elements, 3.865 mm, f/2.18

- lens: US10437010B2/embodiment-2
- source: US10437010B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.865
- f_number: 2.18
- half_field_deg: 37.49
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.865 mm at f/2.18, with a half field of
37.49 degrees.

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
- Half field: 37.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop in the patent, stop |
| 2 | -8.681 | 0.23 | 1.6613 / 20.37 | 1 in the patent, element 1, asphere |
| 3 | -18.418 | 0.025 | air | 2 in the patent, asphere |
| 4 | 2.049 | 0.689 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | -11.189 | 0.415 | air | 4 in the patent, asphere |
| 6 | 12.185 | 0.22 | 1.6397 / 23.53 | 5 in the patent, element 3, asphere |
| 7 | 4.517 | 0.25 | air | 6 in the patent, asphere |
| 8 | -9.432 | 0.274 | 1.6509 / 21.52 | 7 in the patent, element 4, asphere |
| 9 | -24.37 | 0.379 | air | 8 in the patent, asphere |
| 10 | -1.933 | 0.5 | 1.8208 / 42.71 | 9 in the patent, element 5, asphere |
| 11 | -1.179 | 0.03 | air | 10 in the patent, asphere |
| 12 | 8.754 | 0.638 | 1.8513 / 40.1 | 11 in the patent, element 6, asphere |
| 13 | 6.386 | 0.05 | air | 12 in the patent, asphere |
| 14 | 2.396 | 0.306 | 1.6713 / 19.24 | 13 in the patent, element 7, asphere |
| 15 | 1.131 | 0.83 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.4831E-03 | 4.3345E-03 | 9.4001E-04 | -5.0084E-02 | 5.5413E-02 | 6.1995E-04 | -1.526E-02 |
| 3 | 0 | 2.0849E-02 | -4.6384E-02 | 2.9869E-02 | -1.2922E-02 | 8.6287E-03 | 3.4979E-03 | -5.892E-03 |
| 4 | -0.17999 | 2.0653E-02 | -7.6971E-02 | 7.4277E-02 | -4.4121E-02 | -5.1209E-03 | 1.4302E-02 | -7.7456E-03 |
| 5 | 0 | -5.7598E-02 | 1.0499E-02 | -1.8655E-02 | -3.4884E-03 | 1.1256E-02 | -7.5386E-03 | 5.1416E-05 |
| 6 | 0 | -1.0948E-01 | -4.0344E-02 | 5.1283E-02 | -3.577E-03 | 5.9802E-03 | 7.3601E-05 | -1.387E-03 |
| 7 | 0 | -2.9228E-02 | -7.6554E-03 | 2.1561E-02 | -5.9561E-05 | -5.0656E-03 | 3.8293E-05 | 2.7288E-03 |
| 8 | 0 | -1.6118E-02 | 4.9676E-02 | 4.3511E-03 | -2.0909E-02 | 3.6283E-03 | 1.5212E-03 | -2.3464E-04 |
| 9 | 0 | -5.9267E-02 | 3.5987E-02 | -1.0782E-02 | 9.3246E-03 | -2.2686E-03 | -7.368E-04 | 2.2123E-04 |
| 10 | 0 | 2.5845E-02 | 1.5309E-02 | -4.6238E-03 | -7.7001E-05 | 7.2021E-04 | -2.1761E-04 | -2.2526E-05 |
| 11 | -3.4471 | -6.1231E-02 | 4.129E-02 | -3.8673E-03 | -5.1577E-04 | -1.9711E-04 | 2.8618E-05 | 6.6704E-06 |
| 12 | 4.2182 | -1.3997E-03 | -1.1735E-03 | -5.2843E-05 | 1.5553E-05 | -7.5767E-07 | -2.1782E-07 | 8.8817E-09 |
| 13 | -2.5488 | -1.1528E-02 | -1.1689E-03 | 1.89E-04 | -9.3774E-05 | 7.9549E-06 | 1.7028E-06 | -2.4015E-07 |
| 14 | -4.7398 | -4.1781E-02 | 4.5073E-03 | -1.9334E-04 | 1.7696E-05 | 1.779E-06 | -2.2284E-07 | -3.3983E-08 |
| 15 | -5.193 | -3.0562E-02 | 3.8249E-03 | -1.1648E-05 | -1.6783E-05 | 7.3832E-07 | 9.6633E-08 | -2.1131E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.865 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24.844 | mm | 0.199 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.285 | mm | 0.0263 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.263 | mm | 0.0901 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -23.612 | mm | 0.189 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.821 | mm | 0.0226 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -31.517 | mm | 0.252 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.502 | mm | 0.028 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.49 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -25.0664), `f_element4` (calculated -23.8125),
  `f_element7` (calculated -3.53453): the high-dispersion element comes out about 1% stronger than
  printed, as if the patent computed it at another wavelength (about 555 nm) than the d-line index.
