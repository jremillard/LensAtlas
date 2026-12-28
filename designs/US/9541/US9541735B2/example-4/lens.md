# Wide-angle lens, 4 elements, 0.666 mm, f/2.83

- lens: US9541735B2/example-4
- source: US9541735B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.666
- f_number: 2.83
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and 7
aspheric surfaces. The focal length is 0.666 mm at f/2.83, with a half field of 90 degrees.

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
| 1 | 10.003 | 1.417 | 1.5438 / 55.57 | element 1 |
| 2 | 5.747 | 2.308 | air | asphere |
| 3 | 10.135 | 0.996 | 1.5438 / 55.57 | element 2, asphere |
| 4 | 0.988 | 2.545 | air | asphere |
| 5 | 2.209 | 1.475 | 1.6142 / 25.58 | element 3, asphere |
| 6 | 6.632 | 0.443 | air | asphere |
| 7 | infinity | 0.086 | air | stop |
| 8 | 20.845 | 0.91 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -0.824 | 1.56 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.3086 | -1.283E-03 | 5.38E-06 | -6.12E-07 | 7.734E-08 | -3.619E-09 | 0 |
| 3 | 2.864 | 3.359E-03 | -4.212E-04 | 1.45E-05 | -1.485E-07 | -2.638E-09 | 4.354E-14 |
| 4 | -1.02 | 6.895E-02 | -4.266E-03 | 8.205E-03 | 7.095E-04 | 6.159E-05 | -4.335E-08 |
| 5 | 1.399 | 1.583E-02 | 2.227E-03 | 2.037E-03 | 2.696E-03 | -5.58E-04 | 4.944E-08 |
| 6 | 48.08 | 1.307E-01 | 1.503E-01 | 4.193E-01 | -2.076E+00 | 2.312E+00 | -6.316E-02 |
| 8 | 0 | -1.894E-01 | -7.988E-01 | -4.945E+00 | -3.142E+00 | 1.721E+02 | -5.738E+00 |
| 9 | -0.829 | -3.338E-02 | -3.931E-02 | -1.041E-01 | -2.165E-01 | -3.7E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.666 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 1.536 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
