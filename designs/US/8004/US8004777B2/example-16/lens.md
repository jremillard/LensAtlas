# Miniature camera lens, 4 elements, 5.59 mm, f/2.06

- lens: US8004777B2/example-16
- source: US8004777B2
- example: Example 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.59
- f_number: 2.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
5.59 mm at f/2.06.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 5.013 | 1.682 | 1.5891 / 61.1 | element 1, asphere |
| 3 | -3.803 | 0.059 | air | asphere |
| 4 | 5.776 | 0.727 | 1.7847 / 26.3 | element 2, asphere |
| 5 | 2.255 | 0.796 | air | asphere |
| 6 | -20.803 | 2.209 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -2.08 | 0.28 | air | asphere |
| 8 | 4.289 | 0.807 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 1.416 | 1 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.304034 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -15.6962 | 8.70084E-03 | -6.06257E-03 | 1.02547E-03 | -2.52792E-04 | 0 |
| 3 | -9.14744 | -1.73443E-02 | 1.42694E-03 | -4.40464E-04 | -8.9903E-06 | 0 |
| 4 | -2.32448 | -1.84601E-02 | 5.12846E-03 | -7.23612E-04 | 6.38472E-05 | 0 |
| 5 | -3.28527 | -3.44233E-03 | 4.69805E-03 | -8.20006E-04 | 8.16849E-05 | 0 |
| 6 | 28.4835 | 9.09231E-04 | -4.58729E-03 | 2.09311E-03 | -2.52628E-04 | 0 |
| 7 | -1.58784 | 1.19636E-03 | 5.04717E-04 | -5.86183E-04 | 2.06283E-04 | -1.71318E-05 |
| 8 | -25.615 | -5.12895E-02 | 1.08607E-02 | -1.00092E-03 | 4.72232E-05 | -9.42026E-07 |
| 9 | -3.81552 | -3.08506E-02 | 5.72495E-03 | -6.73766E-04 | 4.33641E-05 | -1.10541E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.59 | mm | 0.0224 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.31 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Image height 3.56 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
