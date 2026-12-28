# Miniature camera lens, 3 elements, 3.84 mm, f/3.29

- lens: US7218461B2/example-9
- source: US7218461B2
- example: Example 9, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.84
- f_number: 3.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.84 mm at f/3.29.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.46 | 0.71 | 1.5318 / 56 | element 1, asphere |
| 2 | 3.472 | 0.1 | air | asphere |
| 3 | infinity | 0.91 | air | stop in the patent, stop |
| 4 | -2.36 | 1.03 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -0.958 | 0.75 | air | 4 in the patent, asphere |
| 6 | -0.842 | 0.7 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | -2.995 | 0.471695 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.011126 | 1.5527E-02 | 1.398E-02 | 3.7533E-02 | -1.887E-02 | -4.4812E-02 | 7.6654E-02 |
| 2 | 12.392 | 2.4891E-02 | 1.3928E-02 | 6.6054E-02 | 4.4858E-03 | -6.007E-04 | 0 |
| 4 | 4.9549 | -1.2392E-01 | -2.7659E-01 | 9.3042E-01 | -1.3205E+00 | 8.1553E-01 | 0 |
| 5 | -2.3886 | -2.2914E-01 | 9.4712E-02 | -4.8381E-02 | 2.8331E-03 | 1.1489E-02 | 0 |
| 6 | -1.5083 | 1.0017E-01 | -1.5147E-02 | 1.1263E-03 | -1.2193E-04 | 5.931E-05 | -2.2168E-05 |
| 7 | -14.223 | -8.7486E-03 | 7.4218E-03 | -3.8467E-03 | 6.1223E-04 | 2.3278E-05 | -1.0356E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.84 | mm | 0.0154 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.47 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Image height 2.295 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
