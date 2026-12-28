# Wide-angle lens, 5 elements, 3.02 mm, f/3.1

- lens: US9036277B2/example-2
- source: US9036277B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 3.1
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 3.02 mm at f/3.1, with a half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.529 | 0.45 | 1.535 / 56.1 | element 1, asphere |
| 2 | 2.77 | 0.85 | air | asphere |
| 3 | 6.436 | 0.615 | 1.535 / 56.1 | element 2, asphere |
| 4 | 1.854 | 1.669 | air | asphere |
| 5 | 3.532 | 1.327 | 1.535 / 56.1 | element 3, asphere |
| 6 | -5.113 | 0.97 | air | stop, asphere |
| 7 | 3.758 | 1.242 | 1.535 / 56.1 | element 4, asphere |
| 8 | -1.909 | 0.1 | air | asphere |
| 9 | -1.767 | 0.337 | 1.634 / 23.9 | element 5, asphere |
| 10 | -11.803 | 0.7 | air | asphere |
| 11 | infinity | 0.7 | 1.517 / 64.1 |  |
| 12 | infinity | 3.567 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 4.189E-04 | 5.72E-05 |
| 2 | 0 | 5.528E-03 | 8.078E-04 |
| 3 | 0 | -5.022E-02 | 4.1E-03 |
| 4 | 0 | -7.165E-02 | 8.411E-03 |
| 5 | 0 | -1.13E-02 | -1.217E-03 |
| 6 | 0 | -2.008E-02 | 1.895E-03 |
| 7 | 0 | -2.164E-02 | -1.941E-03 |
| 8 | 0 | 2.324E-02 | 4.284E-04 |
| 9 | 0 | 5.041E-02 | -1.857E-03 |
| 10 | 0 | 2.21E-02 | -5.974E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.36 | mm | 0.0429 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.11 | mm | 0.0409 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.12 | mm | 0.033 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.32 | mm | 0.0266 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
