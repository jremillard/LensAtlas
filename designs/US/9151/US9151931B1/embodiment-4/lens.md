# Miniature camera lens, 5 elements, 4.23 mm, f/2.8

- lens: US9151931B1/embodiment-4
- source: US9151931B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.8
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.23 mm at f/2.8, with a half field of 34.4 degrees.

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
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.97 | 0.408 | 1.535 / 55.7 | element 1, asphere |
| 2 | -7.917 | -0.028 | air | asphere |
| 3 | infinity | 0.157 | air | stop |
| 4 | 5.829 | 0.268 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.841 | 0.604 | air | asphere |
| 6 | 19.079 | 0.911 | 1.535 / 55.7 | element 3, asphere |
| 7 | 100 | 0.318 | air | asphere |
| 8 | 1.87 | 0.517 | 1.544 / 55.9 | element 4, asphere |
| 9 | 11.181 | 0.682 | air | asphere |
| 10 | -2.316 | 0.4 | 1.535 / 55.7 | element 5, asphere |
| 11 | 6.33 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.88036 | -3.9461E-02 | 1.8847E-01 | -9.5734E-01 | 2.6397E+00 | -4.5347E+00 | 4.2614E+00 | -1.68E+00 |
| 2 | -1 | -1.0272E-04 | 4.0721E-03 | -1.6204E-02 | -3.2589E-02 | -8.6781E-02 | 1.2554E-01 | 4.7984E-03 |
| 4 | -1 | 1.7401E-04 | 7.3149E-02 | -2.8126E-02 | -7.6547E-02 | 7.0522E-03 | 2.0766E-01 | -1.5045E-01 |
| 5 | -1.8703 | -2.2607E-02 | 3.2356E-01 | -8.7171E-01 | 1.2666E+00 | -6.3955E-01 | -3.3774E-01 | 3.4746E-01 |
| 6 | -1 | -6.3433E-02 | 9.5684E-02 | -1.6429E-01 | 1.8009E-01 | -1.1619E-01 | 3.8421E-02 | -4.9738E-03 |
| 7 | 34.676 | -2.4297E-01 | 1.9838E-01 | -1.8047E-01 | 1.2512E-01 | -5.6676E-02 | 1.4661E-02 | -1.6989E-03 |
| 8 | -7.0979 | -8.4941E-02 | 6.4145E-02 | -6.9481E-02 | 3.3023E-02 | -9.5482E-03 | 1.6981E-03 | -1.3756E-04 |
| 9 | 1.1848 | -3.5222E-02 | 6.7277E-02 | -5.9965E-02 | 2.6816E-02 | -6.7055E-03 | 9.1946E-04 | -5.6341E-05 |
| 10 | -0.28998 | -1.0963E-01 | 1.2163E-01 | -5.6843E-02 | 2.0594E-02 | -5.5711E-03 | 9.0996E-04 | -6.504E-05 |
| 11 | 2.8115 | -7.7446E-02 | 3.3071E-02 | -1.0536E-02 | 1.8782E-03 | -1.7444E-04 | 6.8907E-06 | -5.9411E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.32 | mm | 0.0346 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.9 | mm | 0.351 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.05 | mm | 0.0324 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.12 | mm | 0.025 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
