# Miniature camera lens, 7 elements

- lens: US9477064B1/embodiment-3
- source: US9477064B1
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 7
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
It has 7 elements and 15 aspheric surfaces. The patent prints no focal length; the table gives 2.972 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.656 | 3.62 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.334 | 1.688 | air | asphere |
| 3 | 4.078 | 1 | 1.514 / 56.8 | element 2, asphere |
| 4 | 1.593 | 1.521 | air | asphere |
| 5 | -6.455 | 0.624 | 1.544 / 55.9 | element 3, asphere |
| 6 | -2.313 | 0.097 | air | asphere |
| 7 | -11.046 | 0.567 | 1.53 / 55.8 | element 4, asphere |
| 8 | -8.651 | 0.05 | air | asphere |
| 9 | infinity | 0.577 | air | stop, asphere |
| 10 | 2.567 | 1.217 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.614 | 0.066 | air | asphere |
| 12 | -1.454 | 0.5 | 1.639 / 23.5 | element 6, asphere |
| 13 | -10.809 | 0.544 | air | asphere |
| 14 | 2.666 | 1.36 | 1.544 / 55.9 | element 7, asphere |
| 15 | 2.394 | 0.7 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.13891 | 2.4405E-04 | -8.3909E-06 | -7.839E-07 | 5.9638E-08 | -1.9372E-09 | 2.8036E-11 | -1.4192E-13 |
| 2 | 0.403 | 6.8248E-04 | -2.3167E-04 | 2.228E-05 | -2.1171E-06 | 9.1365E-08 | -2.8794E-09 | -2.4869E-10 |
| 3 | -0.68451 | -6.1203E-03 | 1.2617E-03 | -1.5438E-04 | 1.119E-05 | 0 | 0 | 0 |
| 4 | -0.90903 | 4.406E-03 | 2.8437E-03 | 8.5461E-04 | -6.0812E-05 | 0 | 0 | 0 |
| 5 | 18.694 | -9.8044E-03 | 2.6331E-02 | 2.2363E-03 | -1.1652E-02 | 0 | 0 | 0 |
| 6 | -10.19 | 1.9516E-02 | 4.5943E-02 | -1.8903E-02 | -6.1007E-03 | 3.4065E-03 | 0 | 0 |
| 7 | 89.784 | 4.8235E-02 | -8.0865E-03 | -1.7307E-02 | 7.9245E-03 | 3.2519E-03 | 0 | 0 |
| 8 | 39.76 | -1.3338E-01 | 7.3214E-02 | -3.6081E-02 | 8.5136E-03 | 0 | 0 | 0 |
| 10 | -3.0612 | -4.8184E-02 | 1.7425E-02 | -8.777E-03 | 2.8522E-03 | 0 | 0 | 0 |
| 11 | -0.14302 | 2.0466E-01 | -3.2922E-01 | 2.7315E-01 | -1.1257E-01 | 1.9077E-02 | 0 | 0 |
| 12 | -4.8796 | 1.5658E-01 | -2.8085E-01 | 2.2347E-01 | -9.308E-02 | 1.5551E-02 | 0 | 0 |
| 13 | 11.07 | 7.6183E-02 | -6.8592E-03 | -6.6164E-03 | 2.4028E-03 | -2.2014E-04 | 0 | 0 |
| 14 | -11.245 | -3.5255E-02 | 1.0145E-02 | -1.5081E-03 | 1.5376E-04 | -6.6936E-06 | -5.5074E-06 | 0 |
| 15 | -0.37482 | -6.7814E-02 | 1.6079E-02 | -3.8075E-03 | 6.0734E-04 | -5.997E-05 | 2.6373E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.523 | mm | 0.059 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.972 mm follows from the table.
- The empty cells of A12 in the table of aspheric terms are not marked. The numbers are placed on
  the surfaces where the lens is sharpest; other places are nearly as sharp.
