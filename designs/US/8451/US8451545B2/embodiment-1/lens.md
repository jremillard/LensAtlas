# Miniature camera lens, 5 elements, 4.33 mm, f/2.85

- lens: US8451545B2/embodiment-1
- source: US8451545B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.33
- f_number: 2.85
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.33 mm at f/2.85, with a
half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6642 | 0.533 | 1.544 / 55.9 | element 1, asphere |
| 2 | 10.8764 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 3.1133 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.75955 | 0.48 | air | asphere |
| 6 | -39.8591 | 0.428 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.4935 | 0.618 | air | asphere |
| 8 | -9.6631 | 0.941 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.86575 | 0.221 | air | asphere |
| 10 | -1.42336 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.68083 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.833767 | -1.58232E-02 | 3.16938E-04 | 1.90293E-02 | -5.0798E-02 | 5.91719E-02 | -5.98706E-03 |
| 2 | -39.0332 | -5.27194E-02 | 1.25386E-01 | 1.88684E-02 | -1.0904E-01 | 1.38384E-01 | -3.21924E-02 |
| 4 | 1.21872 | -2.04864E-01 | 3.13222E-01 | -1.52843E-01 | -1.11414E-01 | 1.47237E-01 | -4.62316E-02 |
| 5 | 2.03126 | -1.94118E-01 | 2.12571E-01 | -1.99473E-01 | 8.67946E-02 | -7.44427E-02 | 2.34564E-02 |
| 6 | 48.6797 | -8.09187E-02 | 4.62327E-03 | 5.20006E-02 | -3.08929E-02 | 2.67335E-02 | -6.97206E-03 |
| 7 | 7.54311 | -8.28529E-02 | 1.53407E-02 | -9.65766E-03 | 1.31648E-02 | 1.0269E-03 | -2.51979E-05 |
| 8 | -48.8982 | -8.9734E-02 | 1.16317E-02 | -1.94228E-02 | 1.12452E-03 | 1.02765E-03 | -3.01649E-04 |
| 9 | -3.79352 | -7.31056E-02 | 2.59666E-02 | -1.31784E-02 | 7.66627E-04 | 5.36162E-04 | 3.72636E-07 |
| 10 | -9.21378 | -4.01086E-02 | 3.20483E-03 | 1.66134E-03 | -2.30318E-04 | 9.7522E-06 | -7.38679E-07 |
| 11 | -17.1541 | -3.57146E-02 | 4.81697E-03 | -8.15651E-04 | 2.65513E-05 | 6.45422E-06 | -2.63112E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.33 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.54 | mm | 0.0283 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.88 | mm | 0.055 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.74 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.68 | mm | 0.0134 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
