# Miniature camera lens, 5 elements, 3.88 mm, f/2.4

- lens: US9201217B2/embodiment-4
- source: US9201217B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.4
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Imaging optical lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.88 mm at f/2.4, with a half field
of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.4992 | 0.69 | 1.535 / 55.7 | element 1, asphere |
| 3 | 91.1 | 0.075 | air | asphere |
| 4 | 123.851 | 0.28 | 1.633 / 23.6 | element 2, asphere |
| 5 | 2.8493 | 0.32 | air | asphere |
| 6 | 11.8807 | 0.66 | 1.546 / 55.9 | element 3, asphere |
| 7 | 69.2 | 0.29 | air | asphere |
| 8 | -4.193 | 0.63 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.0169 | 0.57 | air | asphere |
| 10 | -0.7972 | 0.41 | 1.535 / 55.7 | element 5, asphere |
| 11 | -3.7093 | 0.03 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64 |  |
| 13 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3066 | 1.0298E-02 | 2.7183E-02 | -7.368E-02 | 1.1444E-01 | -8.5728E-02 | 1.1503E-03 | 0 |
| 3 | 90 | -1.342E-01 | 3.3719E-01 | -5.189E-01 | 4.2809E-01 | -5.019E-01 | 3.0339E-01 | 0 |
| 4 | 90 | -1.9968E-01 | 5.7905E-01 | -6.8988E-01 | 2.1672E-01 | -9.3103E-02 | 1.6031E-01 | 0 |
| 5 | -33.1344 | 4.9917E-02 | 2.2606E-01 | -3.0544E-01 | 3.9363E-01 | -4.9766E-01 | 3.1962E-01 | 0 |
| 6 | 74.8523 | -1.9561E-01 | -1.6595E-02 | 4.7649E-01 | -1.5966E+00 | 2.1784E+00 | -1.2415E+00 | 0 |
| 7 | 48.8605 | -2.3586E-01 | 8.051E-02 | -1.0498E-01 | -6.7808E-02 | 1.0642E-01 | -3.9756E-02 | 0 |
| 8 | 1.7617 | -2.7921E-01 | -5.6977E-03 | 1.5998E-01 | -2.6109E-01 | -1.3474E-01 | 3.8008E-01 | -1.422248E-01 |
| 9 | -0.7724 | 1.2392E-02 | 4.7964E-02 | -6.9595E-02 | 2.997E-02 | 4.7587E-03 | -1.3518E-05 | -1.45846E-03 |
| 10 | -2.9078 | 1.8158E-01 | -8.7894E-02 | -9.6652E-02 | 9.6997E-02 | -4.9322E-03 | -2.7864E-02 | 1.2519E-02 |
| 11 | -78.7189 | 1.7306E-01 | -1.4989E-01 | 5.4948E-02 | -9.1447E-03 | 9.0552E-06 | 1.7057E-04 | -1.0577E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | -1.6823E-03 |
| 11 | -5.88E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.8286 | mm | 0.0226 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.5541 | mm | 0.0364 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 26.073 | mm | 0.209 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.3357 | mm | 0.0187 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.9732 | mm | 0.0158 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -4.61139): printed fe2 does not follow from the
  printed radii and index 1.633 (table gives -4.611; an index near 1.641 would fit).
- **Doubtful value** `f_element5` (calculated -1.99596): printed fe5 does not follow from the
  printed radii, thickness and index (table gives -1.996).
