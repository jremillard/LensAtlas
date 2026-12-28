# Wide-angle lens, 4 elements, 1.61 mm, f/2.2

- lens: US8842379B2/embodiment-1
- source: US8842379B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.61
- f_number: 2.2
- half_field_deg: 47.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.61 mm at f/2.2, with a half field of
47.7 degrees.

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
- Half field: 47.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.077 | 0.501 | 1.634 / 23.8 | element 1, asphere |
| 2 | 0.671 | 0.225 | air | asphere |
| 3 | infinity | 0.006 | air | stop |
| 4 | 2.658 | 0.711 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.623 | 0.117 | air | asphere |
| 6 | -0.268 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | -0.627 | 0.03 | air | asphere |
| 8 | 0.628 | 0.523 | 1.544 / 55.9 | element 4, asphere |
| 9 | 5.999 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.471 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.5726 | 8.4874E-01 | -1.2143E+00 | 2.2627E+00 | -1.3009E+00 | 0 |
| 2 | 0.43424 | 2.4433E-01 | 1.564E+00 | 7.4184E+00 | -8.851E+01 | 0 |
| 4 | -3.8442 | -9.9473E-02 | -1.0976E+00 | -9.1732E+00 | 2.2519E+01 | 0 |
| 5 | -1.0381 | -3.0549E-01 | -9.566E-01 | -3.4625E+00 | 7.2677E+00 | 0 |
| 6 | -2.3587 | -1.013E+00 | 9.372E-01 | 2.9217E+00 | 9.2373E+00 | -1.8398E+01 |
| 7 | -0.72075 | 4.9129E-01 | -6.4154E-01 | 1.8828E+00 | -3.9703E-01 | 0 |
| 8 | -8.3039 | -2.1133E-01 | -7.5845E-02 | 2.7716E-01 | -2.4232E-01 | 0 |
| 9 | 1 | -2.6466E-01 | 1.3751E-01 | -1.007E-02 | -3.3634E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.61 | mm | 0.00644 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.38 | mm | 0.043 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.01 | mm | 0.00808 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.25 | mm | 0.01 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
