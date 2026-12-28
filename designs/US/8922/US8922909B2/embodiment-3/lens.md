# Miniature camera lens, 5 elements, 3.72 mm, f/2.23

- lens: US8922909B2/embodiment-3
- source: US8922909B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 2.23
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.72 mm at f/2.23, with a
half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.773 | 0.561 | 1.544 / 55.9 | element 1, asphere |
| 2 | 19.077 | 0.026 | air | asphere |
| 3 | infinity | 0.039 | air | stop |
| 4 | 2.004 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.299 | 0.362 | air | asphere |
| 6 | -27.186 | 0.444 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.506 | 0.448 | air | asphere |
| 8 | -0.609 | 0.3 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.031 | 0.03 | air | asphere |
| 10 | 1.333 | 1.195 | 1.535 / 55.7 | element 5, asphere |
| 11 | 2.523 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.74089 | -9.7144E-03 | 6.0601E-03 | -2.6776E-02 | -5.7273E-02 | 2.0966E-01 | -2.2964E-01 | 7.1422E-02 |
| 2 | 0 | -4.0634E-02 | 8.0257E-02 | -2.5643E-02 | -1.8898E-01 | 1.7287E-01 | -9.666E-02 | 7.0652E-02 |
| 4 | -14.645 | 2.4701E-02 | -6.9002E-02 | -5.3423E-03 | 7.5517E-02 | -1.0039E-01 | -2.2328E-01 | 2.6241E-01 |
| 5 | -4.5241 | 7.1973E-02 | 2.141E-02 | -4.016E-01 | 1.5419E+00 | -2.9198E+00 | 2.7105E+00 | -9.8661E-01 |
| 6 | -10.486 | -4.0175E-02 | -1.2917E-02 | 5.7505E-02 | -3.1388E-02 | -1.5407E-01 | 3.9953E-01 | -2.064E-01 |
| 7 | 3.1869 | 1.0018E-02 | -1.4325E-01 | 4.4378E-01 | -6.9808E-01 | 6.0487E-01 | -2.3358E-01 | 4.3455E-02 |
| 8 | -3.6037 | -2.8387E-01 | 2.8247E-01 | -3.5626E-02 | -4.176E-02 | 6.113E-03 | 2.2746E-02 | -1.2156E-02 |
| 9 | -0.72059 | 7.5879E-02 | 7.895E-03 | 3.7322E-02 | -7.15E-04 | -4.5614E-03 | -1.5942E-03 | 6.02E-04 |
| 10 | -15.56 | -1.0345E-01 | 5.6197E-02 | -3.0877E-02 | 1.0422E-02 | -1.6199E-03 | 7.7794E-05 | 2.3766E-06 |
| 11 | -10.263 | -5.2325E-02 | 1.395E-02 | -4.2635E-03 | 5.5549E-04 | 9.5805E-06 | -1.1168E-05 | 9.1396E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.55 | mm | 0.0284 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.04 | mm | 0.0403 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.23 | mm | 0.0258 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.91 | mm | 0.0313 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
