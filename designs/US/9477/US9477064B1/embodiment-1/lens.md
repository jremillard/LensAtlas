# Miniature camera lens, 6 elements

- lens: US9477064B1/embodiment-1
- source: US9477064B1
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing apparatus".
It has 6 elements and 12 aspheric surfaces. The patent prints no focal length; the table gives 2.208 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.963 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.344 | 1.552 | air | asphere |
| 3 | -6.496 | 1.058 | 1.544 / 55.9 | element 2, asphere |
| 4 | -2.654 | 0.073 | air | asphere |
| 5 | -24.361 | 0.633 | 1.544 / 55.9 | element 3, asphere |
| 6 | -15.308 | 0.05 | air | asphere |
| 7 | infinity | 0.46 | air | stop |
| 8 | 2.147 | 1.428 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.369 | 0.11 | air | asphere |
| 10 | -0.936 | 0.516 | 1.639 / 23.5 | element 5, asphere |
| 11 | -4.153 | 0.162 | air | asphere |
| 12 | 1.692 | 0.994 | 1.544 / 55.9 | element 6, asphere |
| 13 | 2.098 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.4546 | -1.4689E-02 | 1.8974E-03 | -1.0635E-04 | 3.3025E-06 | 0 | 0 |
| 2 | -1.0121 | -6.0816E-04 | -8.9044E-05 | 4.1185E-05 | 3.8514E-04 | 0 | 0 |
| 3 | 13.69 | -1.2196E-02 | 1.2422E-02 | -1.5645E-04 | -3.1952E-03 | 0 | 0 |
| 4 | -19.04 | 2.0861E-02 | 4.1589E-02 | -2.1677E-02 | -8.8396E-03 | 9.4406E-04 | 0 |
| 5 | 90 | 5.2776E-02 | -5.5889E-02 | 2.1256E-02 | -2.9422E-02 | 3.2519E-03 | 0 |
| 6 | 39.791 | -1.7665E-01 | 9.4758E-02 | -6.1702E-02 | 1.2806E-02 | 0 | 0 |
| 8 | -4.4477 | -4.5326E-02 | 2.2416E-02 | -1.6128E-02 | 5.2871E-03 | 0 | 0 |
| 9 | -0.32573 | 2.2606E-01 | -3.2396E-01 | 2.7331E-01 | -1.128E-01 | 1.9077E-02 | 0 |
| 10 | -4.3284 | 1.3537E-01 | -2.7364E-01 | 2.2612E-01 | -9.4986E-02 | 1.5551E-02 | 0 |
| 11 | -90 | 8.3111E-02 | -1.0431E-02 | -7.2902E-03 | 2.5887E-03 | -2.2014E-04 | 0 |
| 12 | -6.7515 | -2.7893E-02 | 8.9968E-03 | -1.4395E-03 | 1.3804E-04 | -6.6936E-06 | -5.5074E-06 |
| 13 | -0.47054 | -7.0179E-02 | 1.0707E-02 | -1.3221E-03 | -4.054E-06 | 1.9083E-05 | -1.5949E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.673 | mm | 0.044 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.208 mm follows from the table.
- The empty cells of A12 in the table of aspheric terms are not marked. The numbers are placed on
  the surfaces where the lens is sharpest; other places are nearly as sharp.
