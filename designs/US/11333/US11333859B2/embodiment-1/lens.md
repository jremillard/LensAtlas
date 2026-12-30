# Miniature camera lens, 6 elements, 3.516 mm, f/1.87

- lens: US11333859B2/embodiment-1
- source: US11333859B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.516
- f_number: 1.87
- half_field_deg: 39.49
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +--++- refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.516 mm at f/1.87, with a half field of 39.49 degrees.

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
- Half field: 39.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.277 | air | stop in the patent, stop |
| 2 | 1.652 | 0.49 | 1.5457 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 1.626 | 0.068 | air | 2 in the patent, asphere |
| 4 | 1.555 | 0.231 | 1.6672 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.463 | 0.137 | air | 4 in the patent, asphere |
| 6 | 3.605 | 0.4 | 1.5457 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 3.456 | 0.03 | air | 6 in the patent, asphere |
| 8 | 2.909 | 0.363 | 1.5456 / 56.03 | 7 in the patent, element 4, asphere |
| 9 | -60.648 | 0.453 | air | 8 in the patent, asphere |
| 10 | 3.012 | 0.527 | 1.5457 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -12.558 | 0.678 | air | 10 in the patent, asphere |
| 12 | 6.86 | 0.465 | 1.5456 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 1.656 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.3 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.65853 | -3.1747E-02 | 4.2516E-02 | -1.5384E-01 | 2.9366E-01 | -3.2139E-01 | 1.7453E-01 | -2.9363E-02 |
| 3 | -15.137 | -8.7675E-02 | 2.2165E-01 | -3.1881E-01 | 3.9247E-01 | -2.246E-01 | -2.2736E-02 | 1.0629E-01 |
| 4 | -4.2791 | -4.2586E-01 | 5.3456E-01 | -2.7784E-01 | -5.6494E-03 | 6.6752E-02 | -1.3964E-01 | 1.1478E-01 |
| 5 | -1.0065 | -2.0483E-01 | 3.1589E-01 | -4.6042E-01 | 1.2931E+00 | -2.3864E+00 | 2.1029E+00 | -7.0838E-01 |
| 6 | 10.23 | -3.1047E-02 | -3.3706E-02 | 1.3003E-01 | -8.3569E-01 | 1.596E+00 | -1.3295E+00 | 4.8191E-01 |
| 7 | -63.157 | -3.503E-01 | -1.2366E-01 | 1.477E+00 | -2.7524E+00 | 2.4422E+00 | -1.1099E+00 | 2.7447E-01 |
| 8 | 2.7651 | -6.6364E-01 | 4.2333E-01 | 1.3314E-01 | 4.5526E-01 | -1.7906E+00 | 1.7088E+00 | -5.2038E-01 |
| 9 | 2738.2 | -2.6429E-01 | 5.7183E-02 | 3.0351E-01 | -4.1175E-01 | 2.0866E-01 | -4.7884E-02 | 4.7227E-03 |
| 10 | -46.64 | -1.2205E-02 | -1.5107E-01 | -6.1206E-02 | 3.447E-01 | -3.2952E-01 | 1.3805E-01 | -2.1869E-02 |
| 11 | -65.114 | -7.4724E-02 | -1.4375E-02 | -8.8447E-02 | 1.4996E-01 | -7.815E-02 | 1.7134E-02 | -1.2111E-03 |
| 12 | -2191.9 | -3.0073E-01 | 1.3066E-01 | 2.0546E-03 | -1.5133E-02 | 4.2487E-03 | -4.4512E-04 | 1.2433E-05 |
| 13 | -15.764 | -1.5986E-01 | 1.1949E-01 | -5.1554E-02 | 1.4217E-02 | -2.4711E-03 | 2.4476E-04 | -1.0438E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.516 | mm | 0.0141 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.49 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 3 of the 4 materials are known glasses
  or plastics that have this index at 555 nm, and 1 fits the d line. So the line named in the patent
  is probably wrong. It is kept here as printed.
