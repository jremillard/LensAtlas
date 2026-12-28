# Miniature camera lens, 5 elements, 3.81 mm, f/2.4

- lens: US8922909B2/embodiment-10
- source: US8922909B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.4
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.81 mm at f/2.4, with a
half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.988 | 0.413 | 1.572 / 58.6 | element 1, asphere |
| 2 | 6.804 | 0.052 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 1.498 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.09 | 0.312 | air | asphere |
| 6 | 9.644 | 0.465 | 1.572 / 58.6 | element 3, asphere |
| 7 | -2.632 | 0.631 | air | asphere |
| 8 | -0.508 | 0.333 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.811 | 0.03 | air | asphere |
| 10 | 2.441 | 1.117 | 1.535 / 55.7 | element 5, asphere |
| 11 | -79.758 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.774 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.79476 | -6.5216E-03 | -8.794E-03 | -2.9802E-02 | -6.3542E-02 | 1.868E-01 | -2.1139E-01 | 7.1408E-02 |
| 2 | 0 | -4.557E-02 | 7.8552E-02 | -4.3003E-02 | -1.8949E-01 | 2.0324E-01 | -1.3683E-01 | 9.4834E-02 |
| 4 | -8.1799 | 4.0284E-02 | -5.072E-02 | 1.5812E-02 | 8.73E-02 | -1.0255E-01 | -2.5787E-01 | 3.0685E-01 |
| 5 | -3.854 | 6.6043E-02 | 2.0801E-02 | -3.9922E-01 | 1.5393E+00 | -2.9222E+00 | 2.7166E+00 | -9.8032E-01 |
| 6 | 3 | -2.6383E-02 | -5.0133E-03 | 6.4172E-02 | -2.8438E-02 | -1.5467E-01 | 3.9717E-01 | -2.0493E-01 |
| 7 | 2.8026 | 1.2618E-02 | -1.3318E-01 | 4.527E-01 | -6.878E-01 | 6.1499E-01 | -2.2653E-01 | 4.733E-02 |
| 8 | -1.8353 | -2.4054E-01 | 2.788E-01 | -1.0997E-02 | -3.2387E-02 | 1.3339E-03 | 1.8217E-02 | -1.5173E-02 |
| 9 | -0.76892 | 1.2256E-01 | 3.9438E-02 | 3.2783E-02 | -1.6683E-03 | -4.9853E-03 | -1.681E-03 | 5.7218E-04 |
| 10 | -25.918 | -1.0017E-01 | 5.5018E-02 | -3.0403E-02 | 1.0473E-02 | -1.6273E-03 | 7.499E-05 | 1.8567E-06 |
| 11 | -1 | -4.7422E-02 | 8.4223E-03 | -2.6272E-03 | 4.5083E-04 | -2.319E-05 | -1.1365E-05 | 1.8555E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.76 | mm | 0.0381 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.12 | mm | 0.065 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.73 | mm | 0.0298 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.45 | mm | 0.0356 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
