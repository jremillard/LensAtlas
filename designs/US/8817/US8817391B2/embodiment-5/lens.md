# Miniature camera lens, 4 elements, 3.19 mm, f/2.56

- lens: US8817391B2/embodiment-5
- source: US8817391B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.56
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical system". It has 4
elements and 8 aspheric surfaces. The focal length is 3.19 mm at f/2.56, with a half field of 35
degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.166 | air | stop |
| 2 | 1.27 | 0.437 | 1.544 / 55.9 | element 1, asphere |
| 3 | -13.452 | 0.085 | air | asphere |
| 4 | -6.275 | 0.331 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.009 | 0.655 | air | asphere |
| 6 | -4.484 | 0.558 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.976 | 0.294 | air | asphere |
| 8 | -5.81 | 0.3 | 1.535 / 55.7 | element 4, asphere |
| 9 | 1.314 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.1 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.239 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1686 | 1.8699E-03 | 5.1264E-02 | -9.1431E-02 | -7.1584E-02 | 2.3824E-01 | -1.4933E-01 | 1.981E-02 |
| 3 | 100 | 6.9248E-02 | -1.5517E-02 | -4.4088E-01 | 7.2971E-01 | -2.6824E-02 | 7.7065E-01 | -2.347E+00 |
| 4 | -60.009 | 1.3707E-01 | -1.8007E-01 | -9.0912E-02 | 2.0492E-01 | 7.4092E-01 | 2.8705E-01 | -2.0462E+00 |
| 5 | 15.072 | 1.7917E-01 | -9.945E-02 | -1.1193E-02 | 1.9947E-01 | 1.3528E-01 | 6.4693E-02 | -1.8298E-01 |
| 6 | 7.8267 | -1.2425E-02 | -6.9141E-03 | 5.8474E-02 | -1.7541E-01 | 2.415E-01 | -1.5368E-01 | 3.9318E-02 |
| 7 | -3.8974 | -1.4334E-01 | 1.3236E-01 | -9.7482E-02 | 5.5514E-02 | 2.3555E-02 | -1.4047E-02 | -2.2876E-03 |
| 8 | -1 | -1.4429E-01 | 4.8225E-03 | 9.1402E-02 | -8.5491E-02 | 4.4362E-02 | -1.2316E-02 | 1.3702E-03 |
| 9 | -8.352 | -1.448E-01 | 8.3068E-02 | -4.1296E-02 | 1.3954E-02 | -3.6211E-03 | 6.4906E-04 | -5.6859E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.78 | mm | 0.0302 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.23 | mm | 0.0178 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.97 | mm | 0.0158 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- The spaces are those for an object at infinity; for an object at 100 mm the patent gives surface 3
  thickness 0.125 mm and f = 3.13 mm.
