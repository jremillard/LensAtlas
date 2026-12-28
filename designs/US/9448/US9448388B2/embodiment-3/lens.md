# Wide-angle lens, 5 elements, 2.397 mm, f/1.8

- lens: US9448388B2/embodiment-3
- source: US9448388B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.397
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.397 mm at
f/1.8, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06992 | air | stop |
| 2 | 2.18692 | 0.314904 | 1.565 / 54.5 | element 1, asphere |
| 3 | 5.98456 | 0.303361 | air | asphere |
| 4 | 3.51198 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.38309 | 0.090275 | air | asphere |
| 6 | 5.58675 | 0.577767 | 1.565 / 58 | element 3, asphere |
| 7 | 189.7979 | 0.215695 | air | asphere |
| 8 | -2.45147 | 0.652764 | 1.565 / 58 | element 4, asphere |
| 9 | -0.90824 | 0.05 | air | asphere |
| 10 | 1.01186 | 0.42186 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.60259 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.330499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -26.350272 | 2.67349E-01 | -5.53953E-01 | 6.98444E-01 | -5.43333E-01 | -2.63851E-06 | -3.44067E-06 |
| 3 | -17.489157 | -4.57997E-02 | -2.34781E-01 | 5.43736E-01 | -1.04531E+00 | 5.62774E-01 | -2.62499E-07 |
| 4 | 13.01426 | -2.56216E-01 | -2.48564E-02 | -1.97287E-01 | -8.38614E-02 | -1.37194E-02 | 1.17763E-04 |
| 5 | -19.801732 | -3.52362E-02 | 2.9215E-03 | -1.26932E-01 | 1.1715E-01 | -2.85024E-02 | -6.03729E-03 |
| 6 | -1.734065 | -1.37493E-01 | 1.89278E-01 | -1.31261E-01 | 4.75596E-02 | -4.31527E-03 | -1.65061E-03 |
| 7 | -50 | -4.38314E-02 | -2.41933E-02 | 2.63258E-02 | -4.45962E-03 | -2.92652E-02 | 1.17027E-02 |
| 8 | -28.152217 | -1.97259E-02 | -3.56832E-02 | 2.80783E-02 | 7.6519E-03 | -2.61612E-02 | 5.96716E-03 |
| 9 | -2.25509 | -5.95402E-02 | -1.89971E-03 | -1.21582E-02 | -6.63077E-04 | 9.30398E-03 | -1.90606E-03 |
| 10 | -4.731395 | -6.84783E-02 | -1.11597E-02 | 1.53746E-03 | -4.76961E-03 | 3.96073E-03 | -8.40673E-04 |
| 11 | -3.136571 | -6.5736E-02 | 8.0456E-03 | -5.32614E-04 | 2.86538E-05 | 3.05329E-06 | -3.06993E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.39718 | mm | 0.00959 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.90219 | mm | 0.0472 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.1643 | mm | 0.0973 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.1444 | mm | 0.0812 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.20772 | mm | 0.0177 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.84036 | mm | 0.0307 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -12.2616): printed focal lengths are at the 555 nm
  reference wavelength, indices are d-line (printed -12.164, d-line calc -12.262).
