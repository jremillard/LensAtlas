# Miniature camera lens, 5 elements, 6.49 mm, f/2.65

- lens: US9823449B1/embodiment-4
- source: US9823449B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.49
- f_number: 2.65
- half_field_deg: 21.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical telephoto imaging lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 6.49 mm at f/2.65, with a half field
of 21.76 degrees.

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
- Half field: 21.76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.58 | 1.09 | 1.535 / 56 | element 1, asphere |
| 2 | -4.72 | 0.06 | air | asphere |
| 3 | -4.95 | 0.24 | 1.609 / 26 | element 2, asphere |
| 4 | 2.97 | 0.21 | air | asphere |
| 5 | infinity | 0.89 | air | stop |
| 6 | 7.54 | 0.25 | 1.535 / 56 | element 3, asphere |
| 7 | 4.44 | 1 | air | asphere |
| 8 | -3.37 | 0.4 | 1.545 / 56 | element 4, asphere |
| 9 | -10.02 | 0.05 | air | asphere |
| 10 | -50.11 | 0.66 | 1.643 / 22 | element 5, asphere |
| 11 | -9.02 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.48295 | 1.6497E-02 | 5.4238E-03 | 2.6117E-03 | -2.5816E-04 | 4.2825E-04 | 1.3094E-04 | 0 |
| 2 | 7.0386 | 9.0404E-02 | -4.2379E-02 | 3.188E-02 | -1.5014E-02 | 3.4597E-03 | 0 | 0 |
| 3 | -5.7548 | 3.8634E-02 | 1.633E-02 | -1.3584E-02 | 5.3068E-03 | 2.5183E-04 | 0 | 0 |
| 4 | -10 | 4.1979E-02 | 4.9234E-02 | 6.5098E-02 | -1.2075E-01 | 1.0187E-01 | 7.0959E-03 | 0 |
| 6 | -45.294 | -2.0157E-01 | 7.6486E-02 | -3.713E-02 | 5.5969E-02 | 2.5086E-02 | -3.0628E-02 | 0 |
| 7 | -21.992 | -1.5505E-01 | 9.1722E-02 | -6.8924E-02 | 1.169E-01 | -6.4292E-02 | 1.4302E-02 | 0 |
| 8 | 2.8645 | 3.3912E-02 | -1.357E-01 | 9.8156E-02 | -3.2335E-02 | 7.4846E-04 | 1.6483E-03 | 0 |
| 9 | 30.451 | 7.1367E-02 | -1.1075E-01 | 7.0262E-02 | -3.098E-02 | 7.9217E-03 | -1.0093E-03 | 4.2021E-05 |
| 10 | -30 | -3.2413E-02 | 3.0347E-02 | -2.0526E-02 | 6.0836E-03 | -7.7994E-04 | 3.6759E-05 | 0 |
| 11 | -20 | -6.5544E-02 | 2.2633E-02 | -3.9317E-03 | -3.1669E-04 | 2.9277E-04 | -5.6791E-05 | 4.4689E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.49 | mm | 0.026 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.02 | mm | 0.0242 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.84 | mm | 0.167 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.52 | mm | 0.0762 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.02 | mm | 0.136 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
