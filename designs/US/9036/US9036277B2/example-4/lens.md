# Wide-angle lens, 5 elements, 2.09 mm, f/2.6

- lens: US9036277B2/example-4
- source: US9036277B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.09
- f_number: 2.6
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 2.09 mm at f/2.6, with a half field of 85 degrees.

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
| 1 | 123.922 | 0.6 | 1.535 / 56.1 | element 1, asphere |
| 2 | 3.006 | 1.456 | air | asphere |
| 3 | 6.933 | 0.6 | 1.535 / 56.1 | element 2, asphere |
| 4 | 1.984 | 1.996 | air | asphere |
| 5 | 4.432 | 3.587 | 1.535 / 56.1 | element 3, asphere |
| 6 | -4.718 | 0.461 | air | stop, asphere |
| 7 | 3.176 | 1.6 | 1.535 / 56.1 | element 4, asphere |
| 8 | -1.909 | 0.1 | air | asphere |
| 9 | -1.835 | 0.35 | 1.634 / 23.9 | element 5, asphere |
| 10 | -33.082 | 0.7 | air | asphere |
| 11 | infinity | 0.7 | 1.517 / 64.1 |  |
| 12 | infinity | 2.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.293E-03 | -3.312E-05 |
| 2 | 0 | 3.961E-03 | 2.003E-04 |
| 3 | 0 | -4.747E-02 | 4.309E-03 |
| 4 | 0 | -6.486E-02 | 5.65E-03 |
| 5 | 0 | -7.403E-03 | -2.905E-05 |
| 6 | 0 | -2.456E-02 | 6.005E-03 |
| 7 | 0 | -3.361E-02 | 1.761E-03 |
| 8 | 0 | 1.734E-02 | 3.224E-03 |
| 9 | 0 | 4.374E-02 | -2.928E-03 |
| 10 | 0 | 1.183E-02 | -6.918E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.09 | mm | 0.00836 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.77 | mm | 0.0462 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.43 | mm | 0.0434 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.95 | mm | 0.0396 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.08 | mm | 0.0246 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
