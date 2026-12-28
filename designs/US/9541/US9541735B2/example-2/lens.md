# Wide-angle lens, 4 elements, 0.679 mm, f/2.79

- lens: US9541735B2/example-2
- source: US9541735B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.679
- f_number: 2.79
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and 8
aspheric surfaces. The focal length is 0.679 mm at f/2.79, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.181 | 1.852 | 1.5438 / 55.57 | element 1, asphere |
| 2 | 5.724 | 2.312 | air | asphere |
| 3 | 9.984 | 0.904 | 1.5438 / 55.57 | element 2, asphere |
| 4 | 0.973 | 2.66 | air | asphere |
| 5 | 2.192 | 1.475 | 1.6142 / 25.58 | element 3, asphere |
| 6 | 6.176 | 0.468 | air | asphere |
| 7 | infinity | 0.07 | air | stop |
| 8 | 39.518 | 0.904 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -0.827 | 1.568 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.4681 | -8.607E-05 | -2.08E-06 | 0 | 0 | 0 | 0 |
| 2 | 0.3945 | -1.668E-03 | 2.804E-06 | -5.987E-07 | 7.83E-08 | -3.663E-09 | 0 |
| 3 | 2.906 | 3.577E-03 | -4.182E-04 | 1.455E-05 | -1.495E-07 | -2.806E-09 | 0 |
| 4 | -0.995 | 7.645E-02 | 7.663E-04 | 7.659E-03 | 5.291E-05 | -1.967E-04 | 0 |
| 5 | 1.409 | 1.569E-02 | 2.914E-03 | 2.313E-03 | 2.647E-03 | -6.132E-04 | 0 |
| 6 | 46.45 | 1.237E-01 | 1.467E-01 | 4.567E-01 | -1.948E+00 | 2.483E+00 | -1.278E-01 |
| 8 | 0 | -1.9E-01 | -7.157E-01 | -4.589E+00 | -3.261E+00 | 1.542E+02 | -1.665E+02 |
| 9 | -0.8027 | -3.969E-02 | -5.662E-02 | -1.053E-01 | -1.67E-01 | -2.172E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.679 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 1.29 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
