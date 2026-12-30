# Miniature camera lens, 6 elements, 4.156 mm, f/2

- lens: US11460668B2/embodiment-1
- source: US11460668B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.156
- f_number: 2
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.156 mm at f/2, with a half field of
36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.351 | air | stop in the patent, stop |
| 2 | 2.078 | 0.499 | 1.5462 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 2.737 | 0.135 | air | 2 in the patent, asphere |
| 4 | 2.032 | 0.203 | 1.6682 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 1.951 | 0.319 | air | 4 in the patent, asphere |
| 6 | 12.254 | 0.505 | 1.5462 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 12.075 | 0.128 | air | 6 in the patent, asphere |
| 8 | -5.317 | 0.38 | 1.6682 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -834.259 | 0.006 | air | 8 in the patent, asphere |
| 10 | 10.399 | 0.731 | 1.5462 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -1.336 | 0.878 | air | 10 in the patent, asphere |
| 12 | 1.477 | 0.198 | 1.5462 / 55.95 | 11 in the patent, element 6, asphere |
| 13 | 0.796 | 0.85 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5187 / 64.17 | 13 in the patent |
| 15 | infinity | 0.687 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.3195 | 7.736E-03 | -9.5675E-02 | 6.7966E-01 | -2.3877E+00 | 5.1678E+00 | -6.9914E+00 | 5.802E+00 |
| 3 | -12.464 | -5.3347E-02 | 3.3298E-01 | -1.0383E+00 | 2.8672E+00 | -6.158E+00 | 9.2832E+00 | -8.9338E+00 |
| 4 | -12.662 | -1.6134E-01 | 1.8115E-01 | -7.5829E-01 | 2.875E+00 | -8.6538E+00 | 1.6855E+01 | -1.9848E+01 |
| 5 | -15.968 | -4.7296E-02 | -1.3132E-01 | -3.0568E-02 | 1.5519E+00 | -6.6872E+00 | 1.4403E+01 | -1.7219E+01 |
| 6 | -210 | -1.9981E-01 | 2.6866E-02 | 1.622E-02 | -8.0195E-01 | 2.734E+00 | -5.509E+00 | 6.5238E+00 |
| 7 | -210 | -3.7573E-01 | 1.902E-01 | -1.0299E+00 | 2.5785E+00 | -3.6466E+00 | 3.4634E+00 | -2.3165E+00 |
| 8 | 17.922 | -3.2502E-01 | 1.7068E-01 | -7.3032E-01 | 1.7407E+00 | -1.5098E+00 | -4.504E-02 | 9.3742E-01 |
| 9 | -1387500000000000000000000000000 | -2.3382E-01 | 3.3936E-02 | 2.2705E-01 | -3.7703E-01 | 3.0443E-01 | -1.4461E-01 | 4.6285E-02 |
| 10 | 32.024 | -1.1819E-01 | -7.4231E-02 | 4.3755E-01 | -8.6616E-01 | 9.5639E-01 | -6.1122E-01 | 2.2658E-01 |
| 11 | -4.7984 | -1.5267E-01 | 1.9289E-01 | -2.0879E-01 | 1.7134E-01 | -1.1184E-01 | 6.0992E-02 | -2.2662E-02 |
| 12 | -13.72 | -3.1359E-01 | 2.2475E-01 | -9.1237E-02 | -1.6607E-02 | 4.2786E-02 | -2.3611E-02 | 6.4292E-03 |
| 13 | -4.2019 | -2.2404E-01 | 2.0664E-01 | -1.4176E-01 | 6.8438E-02 | -2.2775E-02 | 5.086E-03 | -7.2741E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.7032E+00 | 5.4543E-01 |
| 3 | 4.8532E+00 | -1.1017E+00 |
| 4 | 1.2952E+01 | -3.5944E+00 |
| 5 | 1.102E+01 | -2.9316E+00 |
| 6 | -4.1598E+00 | 1.0819E+00 |
| 7 | 9.7982E-01 | -1.9407E-01 |
| 8 | -5.7682E-01 | 1.1296E-01 |
| 9 | -1.1E-02 | 1.4961E-03 |
| 10 | -4.5599E-02 | 3.8714E-03 |
| 11 | 4.5588E-03 | -3.6756E-04 |
| 12 | -8.7339E-04 | 4.6626E-05 |
| 13 | 6.0361E-05 | -2.2151E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.156 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.5 deg | 3.112 | mm | 0.0622 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but all 3 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.5187 is the glass or plastic with 1.51680 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
