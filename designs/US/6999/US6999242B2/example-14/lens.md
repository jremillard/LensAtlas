# Camera lens, 7 elements, 1 mm, f/2.86

- lens: US6999242B2/example-14
- source: US6999242B2
- example: Numerical Example 14, TABLE-US-00043 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.86
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and 3 aspheric surfaces. The focal length is 1 mm at f/2.86, with a half
field of 29 degrees.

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
- Half field: 29.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.701 | 0.21 | 1.8061 / 40.7 | element 1 |
| 2 | 0.876 | 0.28 | air | asphere |
| 3 | 1.641 | 0.31 | 1.84666 / 23.9 | element 2 |
| 4 | 7.676 | 2.58 | air |  |
| 5 | infinity | 0.11 | air | stop |
| 6 | 0.797 | 0.37 | 1.7433 / 49.3 | element 3, asphere |
| 7 | 38.519 | 0.08 | 1.647689 / 33.8 | element 4 |
| 8 | 0.674 | 0.09 | air |  |
| 9 | 2.419 | 0.07 | 1.84666 / 23.9 | element 5 |
| 10 | 1.359 | 0.25 | 1.603112 / 60.6 | element 6 |
| 11 | -2.632 | 0.72 | air |  |
| 12 | 3.108 | 0.24 | 1.58913 / 61.3 | element 7, asphere |
| 13 | -25.016 | 0.42 | air |  |
| 14 | infinity | 0.43 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.443921 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.25821 | 2.69487E-01 | -1.72442E-01 | 1.53228E-01 | -1.20333E-01 | 4.19943E-02 |
| 6 | -0.0988795 | -7.77363E-02 | -4.83226E-02 | -1.6917E-01 | 7.89854E-03 | 0 |
| 12 | -2.86549 | -2.1954E-02 | 1.90603E-01 | -6.03124E-01 | 7.172E-01 | -5.2966E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
