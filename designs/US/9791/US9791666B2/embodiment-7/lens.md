# Miniature camera lens, 4 elements, 3.45 mm, f/2.15

- lens: US9791666B2/embodiment-7
- source: US9791666B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.45
- f_number: 2.15
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.45 mm at f/2.15, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.287 | air | stop |
| 2 | 1.149 | 0.619 | 1.542 / 62.9 | element 1, asphere |
| 3 | -5.397 | 0.05 | air | asphere |
| 4 | 4.467 | 0.35 | 1.844 / 24.8 | element 2, asphere |
| 5 | 1.386 | 0.804 | air | asphere |
| 6 | -6.731 | 0.717 | 1.81 / 40.9 | element 3, asphere |
| 7 | -1.77 | 0.202 | air | asphere |
| 8 | -0.923 | 0.35 | 1.518 / 63.5 | element 4, asphere |
| 9 | -4.355 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.119 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.2791 | 1.638E-01 | 5.6593E-03 | -2.046E-01 | 3.4207E-01 | -2.0685E-01 | -2.0054E-01 |
| 3 | 12.495 | 2.8711E-03 | 1.8196E-01 | -6.9411E-01 | 1.0676E+00 | -1.0943E+00 | 4.3787E-01 |
| 4 | -35.914 | -6.3327E-02 | 2.7723E-01 | -4.7083E-01 | 3.435E-01 | 3.2944E-01 | -3.3347E-01 |
| 5 | -0.48833 | -6.5232E-02 | 1.3203E-01 | 1.77E+00 | -8.528E+00 | 2.0221E+01 | -1.6229E+01 |
| 6 | -11.202 | -1.4191E-01 | -1.5151E-01 | -1.3307E-01 | 7.0483E-01 | -2.0154E+00 | 1.6506E+00 |
| 7 | -12.423 | -1.8106E-01 | 5.8948E-01 | -2.6832E+00 | 5.5491E+00 | -5.3893E+00 | 2.0265E+00 |
| 8 | -0.22386 | 8.2051E-01 | -8.4785E-01 | -2.0183E+00 | 7.6457E+00 | -8.4344E+00 | 3.2815E+00 |
| 9 | 5.8622 | 4.1503E-01 | -1.0656E+00 | 1.1148E+00 | -6.0109E-01 | 1.3333E-01 | -4.6614E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.0138 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.51 | mm | 0.0201 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
