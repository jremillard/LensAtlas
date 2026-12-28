# Miniature camera lens, 4 elements, 6.81 mm, f/2.78

- lens: US10306031B2/embodiment-6
- source: US10306031B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.81
- f_number: 2.78
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
assembly, imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 6.81 mm at f/2.78, with a half field of 22.2 degrees.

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
- Half field: 22.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.245 | air | stop |
| 2 | 2.471 | 1.383 | 1.545 / 56 | element 1, asphere |
| 3 | -3.129 | 0.067 | air | asphere |
| 4 | -1.938 | 0.458 | 1.584 / 28.2 | element 2, asphere |
| 5 | 6.817 | 0.242 | air | asphere |
| 6 | 2.624 | 1.263 | 1.584 / 28.2 | element 3, asphere |
| 7 | 14.968 | 1.079 | air | asphere |
| 8 | -1.598 | 0.35 | 1.511 / 56.8 | element 4, asphere |
| 9 | -3.133 | 1 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.95 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.9544 | -5.4291E-03 | -4.3583E-03 | -5.9484E-03 | 2.7408E-03 | -1.5943E-03 | 0 | 0 |
| 3 | 1.9502 | 2.7683E-02 | -2.458E-02 | 1.6146E-03 | 2.5221E-03 | -6.657E-04 | 0 | 0 |
| 4 | -1.3014 | 1.523E-01 | -7.6709E-02 | 2.9976E-02 | -8.9084E-03 | 1.7879E-03 | 0 | 0 |
| 5 | -89.801 | 5.9341E-02 | 4.0884E-02 | -2.2847E-02 | 1.1509E-02 | -3.3948E-03 | 0 | 0 |
| 6 | 0.37419 | -1.0367E-01 | 8.1082E-02 | -2.9173E-02 | 4.4676E-03 | 3.137E-03 | -1.3553E-03 | 0 |
| 7 | -48.481 | -1.3767E-02 | 2.2875E-02 | -2.632E-02 | 3.368E-02 | -1.8795E-02 | 5.1013E-03 | 0 |
| 8 | 0.16313 | 2.231E-04 | -2.5263E-02 | 6.1054E-02 | -5.7598E-02 | 4.108E-02 | -1.7362E-02 | 3.6188E-03 |
| 9 | 0.14569 | -1.0464E-02 | -2.2952E-03 | -1.8506E-03 | 7.7556E-03 | -5.8062E-03 | 1.762E-03 | -1.962E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.81 | mm | 0.0272 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.53 | mm | 0.0202 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.25 | mm | 0.042 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.92 | mm | 0.0554 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
