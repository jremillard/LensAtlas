# Miniature camera lens, 6 elements, 4.173 mm, f/2.2

- lens: US10606037B2/embodiment-2
- source: US10606037B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.173
- f_number: 2.2
- half_field_deg: 43.21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.173 mm at f/2.2, with a half field of
43.21 degrees.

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
- Half field: 43.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop in the patent, stop |
| 2 | 1.896 | 0.456 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.524 | 0.04 | air | 2 in the patent, asphere |
| 4 | 4.802 | 0.215 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.6 | 0.455 | air | 4 in the patent, asphere |
| 6 | -4.591 | 0.3 | 1.9591 / 17.47 | 5 in the patent, element 3, asphere |
| 7 | -10.686 | 0.098 | air | 6 in the patent, asphere |
| 8 | 7.244 | 0.406 | 1.7725 / 49.6 | 7 in the patent, element 4, asphere |
| 9 | -44.975 | 0.694 | air | 8 in the patent, asphere |
| 10 | 14.022 | 0.646 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.222 | 0.816 | air | 10 in the patent, asphere |
| 12 | -1.601 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.657 | 0.145 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.065862 | 9.906E-04 | -1.0355E-02 | -7.6358E-03 | -6.9564E-04 | -1.0497E-02 | 3.3019E-03 | -7.6442E-05 |
| 3 | 10.605 | -6.0633E-02 | 7.5447E-03 | 3.0626E-02 | -3.0573E-02 | -3.0364E-03 | 7.7042E-03 | -2.4612E-03 |
| 4 | -22.209 | -2.2173E-02 | 3.7699E-02 | 2.3893E-02 | 1.0189E-02 | -4.9357E-03 | -2.5278E-03 | 1.1451E-03 |
| 5 | 0 | -3.1085E-03 | -1.6264E-02 | 1.3805E-01 | -1.9888E-01 | 1.4269E-01 | -1.6025E-02 | -1.1773E-02 |
| 6 | 15.554 | -3.0054E-02 | -9.0328E-03 | 2.1516E-02 | -1.1509E-02 | -1.0593E-02 | 7.1971E-03 | 1.0333E-02 |
| 7 | 63.887 | -5.9723E-02 | 3.7303E-02 | 2.1108E-03 | -9.8744E-03 | 5.6552E-03 | -2.2772E-03 | 1.5108E-03 |
| 8 | 9.2767 | -9.5012E-02 | 4.1773E-02 | -3.0815E-03 | -1.2884E-03 | 2.3057E-04 | 1.2954E-04 | -2.298E-05 |
| 9 | 0 | -6.2224E-02 | 5.5788E-03 | -1.9574E-04 | 2.2924E-03 | -4.1713E-04 | 2.2046E-04 | -2.9858E-05 |
| 10 | -19.146 | -3.1129E-02 | 6.8518E-03 | -4.0992E-03 | 4.3015E-04 | 4.7722E-06 | 2.3542E-06 | 3.1515E-07 |
| 11 | -0.35416 | 2.4911E-02 | 4.4418E-03 | -1.9258E-03 | 3.9476E-04 | -1.6086E-05 | -1.768E-06 | -8.425E-08 |
| 12 | -3.2956 | -4.0118E-02 | 7.4181E-03 | 1.2037E-04 | -5.5701E-05 | -5.2337E-06 | 1.1661E-06 | -6.0549E-08 |
| 13 | 3.4659 | -2.9344E-02 | 2.9072E-03 | -2.3082E-04 | 8.8225E-06 | -4.5823E-06 | 7.5879E-07 | -3.9474E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.173 | mm | 0.0167 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.21 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
