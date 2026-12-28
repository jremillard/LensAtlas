# Miniature camera lens, 5 elements, 4.52 mm, f/2.43

- lens: US8379324B2/table-28
- source: US8379324B2
- example: Table 28, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: 2.43
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.52 mm at f/2.43, with a half field of
32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.66587 | 0.695 | 1.544 / 55.9 | element 1, asphere |
| 2 | -9.6314 | 0.017 | air | asphere |
| 3 | infinity | 0.111 | air | stop |
| 4 | -15.9558 | 0.26 | 1.633 / 23.4 | element 2, asphere |
| 5 | 3.3632 | 0.501 | air | asphere |
| 6 | -5.1858 | 0.373 | 1.633 / 23.4 | element 3, asphere |
| 7 | -7.2144 | 0.611 | air | asphere |
| 8 | 34.356 | 0.821 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.06782 | 0.249 | air | asphere |
| 10 | -1.15474 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 4.8309 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.278 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.705176 | 1.77464E-02 | 2.29635E-02 | -4.4788E-02 | 5.63473E-02 | -3.40211E-02 | 6.31528E-03 | 0 |
| 2 | -1 | 4.95414E-02 | -3.95821E-02 | 4.01476E-02 | -3.82602E-02 | 1.11513E-02 | 2.86369E-03 | 0 |
| 4 | 264.902 | 4.97176E-02 | -6.2636E-03 | -3.21105E-03 | 7.98554E-02 | -1.31953E-01 | 8.41915E-02 | 0 |
| 5 | -1 | -1.28393E-02 | 1.60346E-02 | 3.02444E-02 | -6.66269E-02 | 4.80269E-02 | 7.66567E-09 | 0 |
| 6 | -55.7502 | -2.71828E-01 | 8.57194E-02 | -1.22238E-01 | 4.79552E-02 | 3.72205E-02 | 7.64028E-09 | 0 |
| 7 | -1 | -1.97287E-01 | 1.02856E-01 | -8.92083E-02 | 6.54822E-02 | -1.81216E-02 | 7.8889E-03 | 0 |
| 8 | 200 | -1.44461E-01 | 5.63103E-02 | 1.05429E-02 | -1.70016E-02 | 6.53248E-03 | -1.32392E-03 | 0 |
| 9 | -1.03629 | 1.02012E-01 | -4.14257E-02 | 3.494E-02 | -1.19017E-02 | 1.05322E-03 | 4.18746E-05 | 0 |
| 10 | -2.79849 | 9.55319E-02 | -4.22517E-02 | 7.74576E-03 | -6.54463E-04 | 5.55113E-05 | -3.58259E-06 | -1.15024E-07 |
| 11 | -1 | -2.53796E-02 | -6.81526E-03 | 1.61792E-03 | -6.48162E-05 | -2.87615E-05 | -1.56491E-06 | 7.98686E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.37 | mm | 0.035 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -31.38 | mm | 0.251 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.92 | mm | 0.0154 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.71 | mm | 0.0137 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
