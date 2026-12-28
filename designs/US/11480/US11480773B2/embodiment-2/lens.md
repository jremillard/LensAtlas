# Miniature camera lens, 5 elements, 3.76 mm, f/2.27

- lens: US11480773B2/embodiment-2
- source: US11480773B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 2.27
- half_field_deg: 39.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including five lenses of +−++− refractive powers". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.76 mm at f/2.27, with a half field of 39.55 degrees.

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
- Half field: 39.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.245 | air | stop in the patent, stop |
| 2 | 1.275 | 0.45 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 5.465 | 0.156 | air | 2 in the patent, asphere |
| 4 | -165.615 | 0.209 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 4.25 | 0.295 | air | 4 in the patent, asphere |
| 6 | 9.996 | 0.201 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 10.774 | 0.599 | air | 6 in the patent, asphere |
| 8 | -5.505 | 0.792 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -0.736 | 0.191 | air | 8 in the patent, asphere |
| 10 | -2.44 | 0.201 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 1.045 | 0.3 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.796 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.099497 | 5.9468E-02 | -4.961E-01 | 2.0187E+00 | -4.6619E+00 | 5.8127E+00 | -3.5612E+00 | 6.6377E-01 |
| 3 | 34.641 | -9.8547E-02 | 3.9166E-01 | -1.8263E+00 | 4.8085E+00 | -7.6566E+00 | 6.5749E+00 | -2.5431E+00 |
| 4 | 199.71 | 9.3877E-02 | -1.8853E-01 | 1.528E+00 | -4.3052E+00 | 6.926E+00 | -6.0385E+00 | 2.2283E+00 |
| 5 | 20.936 | -4.7347E-02 | 1.2108E+00 | -6.0293E+00 | 2.0576E+01 | -4.0508E+01 | 4.2644E+01 | -1.8064E+01 |
| 6 | 88.538 | -6.1026E-01 | 3.521E+00 | -2.1635E+01 | 7.4951E+01 | -1.4853E+02 | 1.565E+02 | -6.8131E+01 |
| 7 | 98.651 | -4.3638E-02 | -1.2296E+00 | 4.3854E+00 | -8.7321E+00 | 9.8416E+00 | -5.6727E+00 | 1.2525E+00 |
| 8 | 11.779 | -1.1463E-01 | 1.4858E-01 | -2.1256E-01 | 8.5964E-02 | 5.4646E-02 | -4.5383E-02 | 8.3527E-03 |
| 9 | -1.0378 | 5.8715E-01 | -9.8048E-01 | 1.0982E+00 | -8.4128E-01 | 3.9848E-01 | -1.0034E-01 | 1.0155E-02 |
| 10 | -35.993 | -6.8849E-02 | -3.5317E-02 | 5.6817E-02 | -2.7287E-02 | 6.4884E-03 | -7.691E-04 | 3.6271E-05 |
| 11 | -10.083 | -1.0478E-01 | 5.8336E-02 | -2.598E-02 | 7.3332E-03 | -1.2742E-03 | 1.2062E-04 | -4.6405E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.55 deg | 3.264 | mm | 0.0653 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
