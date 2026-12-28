# Miniature camera lens, 8 elements, 5.241 mm, f/2

- lens: US11880019B2/embodiment-2
- source: US11880019B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.241
- f_number: 2
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 5.241 mm at f/2, with a half field of
25.2 degrees.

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
- Half field: 25.195 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.503 | air | stop in the patent, stop |
| 2 | 1.748 | 0.633 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 11.095 | 0.05 | air | 2 in the patent, asphere |
| 4 | 4.992 | 0.203 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 10.795 | 0.052 | air | 4 in the patent, asphere |
| 6 | 22 | 0.229 | 1.6701 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 3.682 | 0.172 | air | 6 in the patent, asphere |
| 8 | -96.452 | 0.281 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 19.892 | 0.249 | air | 8 in the patent, asphere |
| 10 | 5.376 | 0.362 | 1.64 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | 6.611 | 0.342 | air | 10 in the patent, asphere |
| 12 | -10.157 | 0.268 | 1.6701 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -8.533 | 0.32 | air | 12 in the patent, asphere |
| 14 | -13.827 | 0.25 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | -5.384 | 0.762 | air | 14 in the patent, asphere |
| 16 | -2.925 | 0.425 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 11.951 | 0.276 | air | 16 in the patent, asphere |
| 18 | infinity | 0.11 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.384 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.99489 | 1.7352E-02 | -9.4856E-03 | 6.5863E-02 | -1.7258E-01 | 2.6871E-01 | -2.59E-01 | 1.4977E-01 |
| 3 | 20.371 | 7.1216E-03 | -1.7406E-03 | -1.9638E-03 | -9.5162E-04 | -5.2365E-04 | -1.8749E-04 | 2.6775E-04 |
| 4 | 0.20966 | 1.9847E-03 | -5.0488E-03 | -5.2287E-03 | -2.0788E-03 | 4.0248E-04 | 1.0589E-03 | 4.9303E-04 |
| 5 | -144.9 | -5.0657E-02 | 1.9055E-01 | -4.0959E-01 | 6.3056E-01 | -7.2462E-01 | 6.2357E-01 | -3.5676E-01 |
| 6 | -344.62 | -5.8758E-02 | 2.9181E-01 | -6.0928E-01 | 9.384E-01 | -1.0605E+00 | 9.0374E-01 | -5.2811E-01 |
| 7 | 2.8378 | -3.8475E-02 | 2.1122E-01 | -4.694E-01 | 1.0123E+00 | -1.7144E+00 | 2.2799E+00 | -1.956E+00 |
| 8 | -1000 | 1.7912E-02 | 1.7315E-01 | -3.6536E-01 | 9.1257E-01 | -1.4425E+00 | 1.601E+00 | -1.1503E+00 |
| 9 | 245.35 | 1.3197E-03 | 1.1981E-01 | -2.0949E-02 | -3.0375E-01 | 1.3776E+00 | -2.9736E+00 | 3.5593E+00 |
| 10 | -29.217 | -1.1894E-01 | 9.2162E-02 | -3.6792E-01 | 1.3521E+00 | -3.2215E+00 | 4.9182E+00 | -4.5934E+00 |
| 11 | -41.418 | -1.2783E-01 | 4.5781E-02 | -3.2654E-01 | 1.1069E+00 | -2.2357E+00 | 2.7726E+00 | -2.0687E+00 |
| 12 | -42.96 | -8.5502E-02 | -2.2358E-01 | 8.182E-01 | -2.3369E+00 | 4.2599E+00 | -4.8869E+00 | 3.3837E+00 |
| 13 | -0.11321 | -7.0453E-02 | -1.0269E-01 | 2.7784E-01 | -4.6365E-01 | 5.4676E-01 | -4.3434E-01 | 2.1263E-01 |
| 14 | -880.11 | -1.1694E-01 | -5.9162E-02 | 3.1858E-02 | 8.8004E-02 | -1.9188E-01 | 1.9278E-01 | -1.1056E-01 |
| 15 | 6.1402 | -1.4707E-02 | -1.2031E-01 | 1.4673E-01 | -1.2065E-01 | 7.5661E-02 | -3.21E-02 | 8.0571E-03 |
| 16 | -2.5715 | -7.7336E-02 | 2.5483E-02 | -3.2592E-03 | 4.7408E-04 | -9.774E-05 | 3.2304E-05 | -4.4041E-06 |
| 17 | -437.63 | -6.4549E-02 | 1.7428E-02 | -4.09E-03 | 7.4687E-04 | -1.429E-04 | 2.5757E-05 | -2.8976E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -4.7547E-02 | 6.309E-03 |
| 3 | 2.5849E-06 | 5.0593E-06 |
| 4 | 1.3174E-05 | 1.9052E-05 |
| 5 | 1.1558E-01 | -1.5728E-02 |
| 6 | 1.7867E-01 | -2.6011E-02 |
| 7 | 9.0416E-01 | -1.7178E-01 |
| 8 | 4.503E-01 | -6.95E-02 |
| 9 | -2.233E+00 | 5.7355E-01 |
| 10 | 2.3752E+00 | -5.2342E-01 |
| 11 | 8.4787E-01 | -1.4729E-01 |
| 12 | -1.2891E+00 | 2.0819E-01 |
| 13 | -5.5776E-02 | 5.8828E-03 |
| 14 | 3.3355E-02 | -3.9704E-03 |
| 15 | -1.0202E-03 | 5.1018E-05 |
| 16 | 7.6942E-08 | -1.3297E-08 |
| 17 | 1.9661E-07 | -3.1587E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.241 | mm | 0.021 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.195 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
