# Miniature camera lens, 5 elements, 3.74 mm, f/2.2

- lens: US9201215B2/embodiment-4
- source: US9201215B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.2
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.74 mm at f/2.2, with a
half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.257 | air | stop |
| 2 | 1.373 | 0.692 | 1.565 / 57.8 | element 1, asphere |
| 3 | 20.964 | 0.04 | air | asphere |
| 4 | -6.758 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | 22.883 | 0.428 | air | asphere |
| 6 | -9.128 | 0.332 | 1.633 / 23.4 | element 3, asphere |
| 7 | -24.533 | 0.256 | air | asphere |
| 8 | -2.693 | 0.337 | 1.634 / 23.8 | element 4, asphere |
| 9 | -3.186 | 0.092 | air | asphere |
| 10 | 2.113 | 0.876 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.552 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.392 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.077423 | -3.7852E-02 | 1.9335E-01 | -8.6105E-01 | 1.6943E+00 | -1.7235E+00 | 6.2686E-01 | 0 |
| 3 | -4.3063 | -7.1956E-02 | -6.5808E-01 | 2.7272E+00 | -5.2494E+00 | 4.9407E+00 | -1.8501E+00 | 0 |
| 4 | -14.03 | 9.8409E-03 | -2.5759E-01 | 1.8726E+00 | -4.1156E+00 | 4.3475E+00 | -1.7244E+00 | 0 |
| 5 | -1 | 9.147E-02 | 2.0762E-01 | -1.6492E-01 | 2.3434E-01 | -4.5728E-01 | 5.8757E-01 | 0 |
| 6 | -9.8388 | -1.5901E-01 | -2.0239E-01 | -1.7362E+00 | 1.0572E+01 | -2.4693E+01 | 2.6739E+01 | -1.11E+01 |
| 7 | 1.467 | 1.2081E-01 | -9.3433E-01 | 7.7857E-01 | 1.0331E+00 | -2.9505E+00 | 2.552E+00 | -7.5282E-01 |
| 8 | -5.1866 | 8.293E-01 | -1.6623E+00 | 1.621E+00 | -1.06E+00 | 4.2108E-01 | -9.5558E-02 | 1.3795E-02 |
| 9 | -0.86778 | 4.5837E-01 | -5.9122E-01 | 3.0042E-01 | -3.3003E-02 | -3.2818E-02 | 1.4473E-02 | -1.8734E-03 |
| 10 | -1.1114 | -3.2394E-01 | 1.0214E-01 | 8.0464E-03 | -1.0688E-02 | 1.895E-03 | -1.3427E-05 | -1.7768E-05 |
| 11 | -4.8537 | -1.6137E-01 | 9.8057E-02 | -5.4238E-02 | 2.0688E-02 | -4.9406E-03 | 6.4478E-04 | -3.4456E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.57 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.2 | mm | 0.0656 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.17 | mm | 0.185 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -37.38 | mm | 0.299 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -23.95 | mm | 0.192 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
