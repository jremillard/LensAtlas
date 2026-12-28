# Wide-angle lens, 6 elements, 1.87 mm, f/2.3

- lens: US10809498B2/example-5
- source: US10809498B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.87
- f_number: 2.3
- half_field_deg: 80
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 11
aspheric surfaces. The focal length is 1.87 mm at f/2.3, with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.899 | 0.299 | 1.5371 / 59.7 | element 1 |
| 2 | 1.01 | 0.687 | air | asphere |
| 3 | 1.399 | 0.393 | 1.5371 / 59.7 | element 2, stop, asphere |
| 4 | 5.671 | 0.029 | air | asphere |
| 5 | 1.84 | 0.516 | 1.5371 / 59.7 | element 3, asphere |
| 6 | -1.275 | 0.177 | air | asphere |
| 7 | -0.708 | 0.266 | 1.6689 / 21.9 | element 4, asphere |
| 8 | -1.851 | 0.032 | air | asphere |
| 9 | 1.241 | 0.681 | 1.5371 / 59.7 | element 5, asphere |
| 10 | 18.312 | 0.381 | air | asphere |
| 11 | 8.642 | 0.25 | 1.6689 / 21.9 | element 6, asphere |
| 12 | 2.195 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5187 / 64 |  |
| 14 | infinity | 0.681 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.653E-02 | 1.475E-01 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | -1.172E-01 | -4.719E-01 | -1.271E+00 | 7.252E+00 | -4.716E+01 | 8.297E+01 | -4.233E+01 |
| 4 | 0 | -8.475E-01 | 1.157E+00 | -1.704E+01 | 9.422E+01 | -2.784E+02 | 4.484E+02 | -2.976E+02 |
| 5 | 0 | -6.486E-01 | 2.962E-01 | -5.342E+00 | 2.177E+01 | -3.851E+01 | 9.067E+01 | -1.134E+02 |
| 6 | 0 | 1.59E-01 | -9.603E-01 | -4.531E+00 | 3.294E+01 | -8.91E+01 | 1.311E+02 | -8.574E+01 |
| 7 | 0 | 1.607E+00 | -4.07E+00 | 6.307E-01 | 3.769E+01 | -7.785E+01 | 2.464E+01 | 4.828E+01 |
| 8 | 0 | 6.198E-01 | -2.333E+00 | 5.917E+00 | -6.294E+00 | 1.836E+00 | 9.901E-01 | -4.126E-01 |
| 9 | 0 | -6.163E-01 | 7.513E-01 | -9.83E-01 | 9.071E-01 | -6.065E-01 | 2.484E-01 | -4.92E-02 |
| 10 | 0 | 1.14E-01 | -3.734E-01 | 3.935E-01 | -2.863E-01 | 1.449E-01 | -5.654E-02 | 1.106E-02 |
| 11 | 0 | -1.556E-01 | 1.694E-02 | -6.489E-01 | 1.182E+00 | -8.595E-01 | 2.847E-01 | -3.569E-02 |
| 12 | 0 | -1.967E-01 | -9.924E-02 | 1.109E-01 | -2.341E-02 | -5.393E-03 | 2.647E-03 | -2.682E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
