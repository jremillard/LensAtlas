# Miniature camera lens, 6 elements, 6.697 mm, f/2.05

- lens: US12449638B2/table-1
- source: US12449638B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.697
- f_number: 2.05
- half_field_deg: 24.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.697 mm at f/2.05, with a half field
of 24.59 degrees.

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
- Half field: 24.595 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.778 | air | stop in the patent, stop |
| 2 | 1.909 | 1.243 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -8.155 | 0.03 | air | 2 in the patent, asphere |
| 4 | -23.239 | 0.237 | 1.6701 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.445 | 0.418 | air | 4 in the patent, asphere |
| 6 | -193.947 | 0.236 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 5.43 | 0.537 | air | 6 in the patent, asphere |
| 8 | 18.495 | 0.239 | 1.5876 / 29.04 | 7 in the patent, element 4, asphere |
| 9 | 12.427 | 1.198 | air | 8 in the patent, asphere |
| 10 | 34.883 | 0.514 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | -35.135 | 0.405 | air | 10 in the patent, asphere |
| 12 | -4.622 | 0.306 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 53.342 | 0.382 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.335 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.31793 | 3.3326E-03 | 4.3676E-04 | -5.4449E-04 | 2.7234E-03 | -4.322E-03 | 3.3599E-03 | -1.4392E-03 |
| 3 | -92.1 | 5.3639E-02 | -8.4518E-02 | 1.1637E-01 | -1.0689E-01 | 5.9942E-02 | -1.9067E-02 | 2.684E-03 |
| 4 | -37.675 | 5.6388E-02 | -4.4391E-02 | 6.6517E-02 | -5.4101E-02 | 2.0124E-02 | -8.5084E-04 | -1.4743E-03 |
| 5 | 16.014 | 2.6292E-03 | 4.5437E-02 | -3.906E-02 | 5.2889E-02 | -3.2143E-02 | -3.629E-02 | 6.3963E-02 |
| 6 | -3283.5 | 9.9815E-02 | -5.5946E-02 | 1.0848E-01 | 3.9435E-01 | -1.9269E+00 | 3.3898E+00 | -3.0499E+00 |
| 7 | 18.083 | 3.1125E-02 | 2.4468E-01 | -1.4291E+00 | 5.4422E+00 | -1.293E+01 | 1.8856E+01 | -1.6407E+01 |
| 8 | 279.56 | -1.9441E-01 | 1.1157E-01 | -1.83E-01 | -8.9428E-01 | 4.7529E+00 | -9.8358E+00 | 1.0518E+01 |
| 9 | -328.16 | -1.1967E-01 | -6.1821E-03 | 3.6257E-02 | -6.6927E-02 | 1.1215E-01 | -1.5594E-01 | 1.3416E-01 |
| 10 | -3918.2 | -4.501E-02 | 1.4419E-02 | -1.5261E-02 | 8.3176E-03 | -3.2399E-03 | 1.1734E-03 | -3.041E-04 |
| 11 | -385.85 | -7.6365E-02 | 2.8993E-02 | -1.8463E-02 | 1.2348E-02 | -6.349E-03 | 2.0178E-03 | -3.5454E-04 |
| 12 | -45.457 | -2.2564E-01 | 1.2068E-01 | -9.8913E-03 | -1.5676E-02 | 7.1946E-03 | -1.4E-03 | 1.3481E-04 |
| 13 | 238.22 | -1.5364E-01 | 8.7472E-02 | -2.0373E-02 | -7.45E-04 | 1.4888E-03 | -3.5464E-04 | 3.9444E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.22E-04 | -3.0154E-05 |
| 3 | 7.254E-05 | -4.5311E-05 |
| 4 | 3.0502E-04 | -2.0376E-06 |
| 5 | -3.4038E-02 | 6.2824E-03 |
| 6 | 1.3998E+00 | -2.5914E-01 |
| 7 | 7.8032E+00 | -1.558E+00 |
| 8 | -5.7596E+00 | 1.2752E+00 |
| 9 | -6.0707E-02 | 1.1364E-02 |
| 10 | 4.3087E-05 | -2.4583E-06 |
| 11 | 3.0948E-05 | -1.006E-06 |
| 12 | -5.6024E-06 | 4.1513E-08 |
| 13 | -1.9961E-06 | 2.9073E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.697 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.962 | mm | 0.0237 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.501 | mm | 0.052 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.668 | mm | 0.0773 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -65.019 | mm | 0.52 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 26.328 | mm | 0.211 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.915 | mm | 0.0633 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.595 deg | 3.1 | mm | 0.062 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated -6.56143): patent computes element focal lengths near
  550 nm (calls the d line 550 nm); nd gives -6.561 vs -6.501.
- **Doubtful value** `f_element5` (calculated 26.5591): same, 26.56 vs 26.328.
