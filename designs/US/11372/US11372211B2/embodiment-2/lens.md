# Miniature camera lens, 6 elements, 4.121 mm, f/2

- lens: US11372211B2/embodiment-2
- source: US11372211B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.121
- f_number: 2
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−−++− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.121 mm at f/2, with a half field of 34.8 degrees.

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
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.401 | air | stop in the patent, stop |
| 2 | 21.763 | 0.274 | 1.5462 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 179.776 | 0.07 | air | 2 in the patent, asphere |
| 4 | 1.249 | 0.304 | 1.6682 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 0.938 | 0.233 | air | 4 in the patent, asphere |
| 6 | 2.95 | 0.579 | 1.5462 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 2.746 | 0.022 | air | 6 in the patent, asphere |
| 8 | 2.034 | 0.29 | 1.6682 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 2.544 | 0.194 | air | 8 in the patent, asphere |
| 10 | 6.91 | 0.511 | 1.5462 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -1.935 | 2.117 | air | 10 in the patent, asphere |
| 12 | 11.365 | 0.37 | 1.5142 / 56.26 | 11 in the patent, element 6, asphere |
| 13 | 1.722 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5183 / 64.17 | 13 in the patent |
| 15 | infinity | 0.202 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 149.44 | 3.0605E-01 | -1.0456E-01 | -1.1149E-01 | 2.9921E-01 | -2.7498E-01 | 1.2369E-01 | -1.8898E-02 |
| 3 | -915750 | 3.6299E-01 | 3.2291E-02 | -2.3799E-01 | 4.0673E-01 | -2.9703E-01 | -7.477E-03 | 1.2677E-01 |
| 4 | -4.602 | -1.7883E-01 | 4.4583E-01 | -3.9332E-01 | 4.4609E-02 | 1.6998E-01 | -9.7363E-02 | 1.1616E-02 |
| 5 | -4.4679 | -2.0079E-01 | 3.6941E-01 | -6.9094E-01 | 1.5928E+00 | -2.5054E+00 | 2.103E+00 | -6.8332E-01 |
| 6 | 7.0602 | -1.3809E-01 | -2.4106E-02 | 1.8751E-01 | -8.2338E-01 | 1.5931E+00 | -1.4222E+00 | 4.588E-01 |
| 7 | -386.38 | -4.3931E-01 | 3.5552E-02 | 1.358E+00 | -2.7579E+00 | 2.4406E+00 | -1.0565E+00 | 1.8931E-01 |
| 8 | -103.13 | -6.4468E-01 | 4.0875E-01 | 1.0394E-01 | 4.1432E-01 | -1.6651E+00 | 1.6459E+00 | -5.1745E-01 |
| 9 | -28.028 | -2.9909E-01 | -4.1648E-02 | 6.6235E-01 | -1.0334E+00 | 8.7804E-01 | -4.1572E-01 | 8.7766E-02 |
| 10 | -99.849 | -5.7111E-02 | -7.6629E-04 | -9.9685E-02 | 3.229E-01 | -2.989E-01 | 1.2141E-01 | -1.862E-02 |
| 11 | -2.1663 | -2.0374E-02 | 7.8552E-02 | -1.4948E-01 | 1.6868E-01 | -7.9839E-02 | 1.7846E-02 | -1.5733E-03 |
| 12 | 31.803 | -2.9136E-01 | 1.2406E-01 | -1.0074E-02 | -1.5805E-02 | 5.8139E-03 | -5.8074E-04 | -6.2419E-06 |
| 13 | -7.2997 | -1.7032E-01 | 1.118E-01 | -4.9782E-02 | 1.4084E-02 | -2.445E-03 | 2.3588E-04 | -9.5847E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.121 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.8 deg | 2.906 | mm | 0.0581 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 3 of the 4 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.5183 is the glass or plastic with 1.51633 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
