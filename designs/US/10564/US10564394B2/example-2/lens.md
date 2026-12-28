# Wide-angle lens, 6 elements, 1.63 mm, f/2.39

- lens: US10564394B2/example-2
- source: US10564394B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.63
- f_number: 2.39
- half_field_deg: 60.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 1.63 mm at f/2.39, with a half field of 60.1 degrees.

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
- Half field: 60.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.809 | 0.345 | 1.5348 / 55.66 | element 1, asphere |
| 2 | 1.202 | 0.883 | air | asphere |
| 3 | infinity | -0.009 | air | stop |
| 4 | 1.827 | 0.697 | 1.5443 / 55.86 | element 2, asphere |
| 5 | -1.405 | 0.198 | air | asphere |
| 6 | 23.439 | 0.21 | 1.6503 / 21.54 | element 3, asphere |
| 7 | 2.312 | 0.12 | air | asphere |
| 8 | -159.598 | 0.737 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -0.747 | 0.035 | air | asphere |
| 10 | -2.987 | 0.31 | 1.6391 / 23.25 | element 5, asphere |
| 11 | 82.236 | 0.051 | air | asphere |
| 12 | 1.977 | 0.41 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 0.862 | 0.25 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.7111E-01 | -3.49809E-01 | 2.5418E-01 | -1.06048E-01 | 1.68999E-02 | 0 | 0 |
| 2 | 0.531502 | 4.86718E-01 | 1.00383E+00 | -5.01632E+00 | 1.08784E+01 | -8.0215E+00 | 0 | 0 |
| 4 | -3.36243 | -4.24428E-02 | -6.67505E-01 | 2.84787E+00 | -1.37578E+01 | 0 | 0 | 0 |
| 5 | 0 | -4.06448E-01 | -3.11136E-01 | 1.11316E+00 | -3.20483E+00 | 0 | 0 | 0 |
| 6 | 0 | -8.91305E-01 | -3.19409E-01 | 2.99668E+00 | -8.0566E+00 | 7.22205E+00 | 0 | 0 |
| 7 | 0.400696 | -5.97792E-01 | 5.61063E-01 | -1.48239E-01 | -4.60255E-01 | 3.77686E-01 | 0 | 0 |
| 8 | 0 | -1.45604E-01 | 7.35653E-01 | -1.65845E+00 | 2.04582E+00 | -1.4425E+00 | 3.8476E-01 | 0 |
| 9 | -3.02592 | -1.67774E-01 | -3.02623E-02 | 1.20562E+00 | -2.984E+00 | 3.57018E+00 | -2.1625E+00 | 5.29046E-01 |
| 10 | 0 | 3.05311E-01 | -3.17984E-01 | -8.51208E-02 | 2.99387E-01 | -2.60502E-01 | 1.03329E-01 | -1.50137E-02 |
| 11 | 0 | 4.19085E-01 | -6.87332E-01 | 5.47065E-01 | -2.73205E-01 | 8.64238E-02 | -1.56533E-02 | 1.21529E-03 |
| 12 | 0 | -1.74202E-01 | -2.99644E-03 | 1.37171E-03 | 2.36033E-02 | -1.47522E-02 | 3.42094E-03 | -2.95009E-04 |
| 13 | -6.45245 | -1.28923E-01 | 4.27165E-02 | -1.64241E-02 | 4.82842E-03 | -3.35157E-04 | -1.24427E-04 | 1.68283E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63 | mm | 0.00652 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.53 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.58 | mm | 0.0126 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.96 | mm | 0.0317 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.27 | mm | 0.0262 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.1 deg | 2.49 | mm | 0.0498 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
