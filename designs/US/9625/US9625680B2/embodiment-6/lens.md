# Wide-angle lens, 5 elements, 2.79 mm, f/2.22

- lens: US9625680B2/embodiment-6
- source: US9625680B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.22
- half_field_deg: 45.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing apparatus and electronic device". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.79 mm at f/2.22, with a half field of 45.7 degrees.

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
- Half field: 45.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.865 | 0.361 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.252 | 0.041 | air | asphere |
| 3 | infinity | 0.28 | air | stop |
| 4 | 6.095 | 0.427 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.825 | 0.226 | air | asphere |
| 6 | -0.851 | 0.51 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.16 | 0.04 | air | asphere |
| 8 | -96.971 | 0.347 | 1.645 / 22.5 | element 4, asphere |
| 9 | 7.371 | 0.05 | air | asphere |
| 10 | 1.02 | 0.59 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.291 | 0.9 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.233 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.4327 | -6.4729E-03 | -7.6849E-01 | 4.1214E+00 | -1.425E+01 | 2.64E+01 | -2.5311E+01 | 9.452E+00 |
| 2 | 23.918 | -2.0079E-01 | 5.9045E-01 | -8.0778E+00 | 4.4864E+01 | -1.4252E+02 | 2.365E+02 | -1.594E+02 |
| 4 | -6.7446 | -1.1745E-01 | -9.7991E-01 | 4.0377E+00 | -1.358E+01 | 1.3687E+01 | -6.3285E-01 | 0 |
| 5 | -16.494 | 5.0799E-02 | -1.9397E+00 | 7.9938E+00 | -2.1637E+01 | 3.4038E+01 | -2.9297E+01 | 1.0828E+01 |
| 6 | -6.4377 | -5.7808E-01 | -2.444E-02 | 1.9369E+00 | 1.1187E+00 | -7.6573E+00 | 7.6666E+00 | -2.5264E+00 |
| 7 | -0.39335 | -2.9817E+00 | 1.3907E+01 | -3.6758E+01 | 5.817E+01 | -5.2209E+01 | 2.455E+01 | -4.7278E+00 |
| 8 | -1 | -3.4281E+00 | 1.1871E+01 | -2.4219E+01 | 2.8737E+01 | -1.9417E+01 | 7.0064E+00 | -1.0652E+00 |
| 9 | 4.9455 | -1.2736E+00 | 2.7938E+00 | -3.8249E+00 | 3.0796E+00 | -1.4112E+00 | 3.4434E-01 | -3.5049E-02 |
| 10 | -12.299 | 1.928E-01 | -2.0731E-01 | 9.9219E-02 | -2.555E-02 | 3.4129E-03 | -1.8644E-04 | 0 |
| 11 | -4.9945 | 7.4693E-02 | -7.9222E-02 | 3.1971E-02 | -6.6789E-03 | 7.0477E-04 | -2.9974E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.39 | mm | 0.0351 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.98 | mm | 0.112 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.61 | mm | 0.0849 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.04 | mm | 0.0403 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
