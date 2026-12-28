# Wide-angle lens, 5 elements, 2.31 mm, f/2.45

- lens: US8743480B2/embodiment-5
- source: US8743480B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.31
- f_number: 2.45
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.31 mm at f/2.45, with a
half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.97 | 0.633 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.106 | 0.301 | air | asphere |
| 3 | -5.135 | 0.489 | 1.544 / 55.9 | element 2, asphere |
| 4 | 29.371 | 0.013 | air | asphere |
| 5 | infinity | 0.096 | air | stop |
| 6 | 4.211 | 1.149 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.97 | 0.418 | air | asphere |
| 8 | -0.485 | 0.34 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.354 | 0.149 | air | asphere |
| 10 | 0.774 | 0.673 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.57 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -19.294 | 2.1438E-02 | -2.9635E-03 | -7.6373E-05 | 2.5028E-04 | -4.888E-05 | 3.7325E-06 | 0 |
| 2 | -15.387 | 3.5915E-02 | -2.2578E-02 | 1.4423E-02 | -5.7353E-03 | 1.3479E-03 | -1.294E-04 | 0 |
| 3 | -17.636 | 8.5944E-02 | -4.9245E-01 | 1.3001E+00 | -1.9528E+00 | 1.547E+00 | -4.909E-01 | 0 |
| 4 | -1 | -2.2305E-01 | 4.1277E-01 | -1.0684E+00 | -3.3364E-02 | 5.7664E+00 | 1.0994E-09 | 0 |
| 6 | -5.0421 | -2.7007E-01 | 2.4827E-01 | -1.8226E+00 | 4.2753E+00 | -4.4923E+00 | 2.6374E+00 | 0 |
| 7 | -6.8061 | -7.1823E-01 | 9.9708E-01 | -1.1837E+00 | 6.5122E-01 | -1.5998E-01 | 1.3063E-02 | 0 |
| 8 | -3.0504 | -7.5406E-01 | 1.9242E+00 | -2.4653E+00 | 1.7253E+00 | -5.9844E-01 | 6.9185E-02 | 2.0868E-05 |
| 9 | -0.53839 | -2.0101E-01 | 7.4025E-01 | -7.0063E-01 | 3.7339E-01 | -1.092E-01 | 1.3533E-02 | 0 |
| 10 | -5.5305 | -2.6492E-03 | -4.8199E-02 | 3.4488E-02 | -1.4523E-02 | 3.4848E-03 | -4.2671E-04 | 1.3439E-05 |
| 11 | -0.69925 | -7.9552E-02 | -2.4962E-02 | 2.638E-02 | -1.097E-02 | 2.403E-03 | -2.7839E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.31 | mm | 0.00924 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.58 | mm | 0.0846 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.99 | mm | 0.0639 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.57 | mm | 0.0126 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.39 | mm | 0.0111 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
