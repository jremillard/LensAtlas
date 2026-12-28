# Miniature camera lens, 6 elements, 3.65 mm, f/2.05

- lens: US11156804B2/embodiment-3
- source: US11156804B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.65
- f_number: 2.05
- half_field_deg: 38.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of −+++−− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.65 mm at f/2.05, with a half field of 38.41 degrees.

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
- Half field: 38.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 1.786 | 0.22 | 1.64 / 23.529 | 1 in the patent, element 1, asphere |
| 3 | 1.129 | 0.057 | air | 2 in the patent, asphere |
| 4 | 1.712 | 0.27 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 3.576 | 0.036 | air | 4 in the patent, asphere |
| 6 | 2.06 | 0.469 | 1.618 / 63.334 | 5 in the patent, element 3, asphere |
| 7 | -38.213 | 0.793 | air | 6 in the patent, asphere |
| 8 | -10.202 | 0.431 | 1.545 / 55.987 | 7 in the patent, element 4, asphere |
| 9 | -3.272 | 0.328 | air | 8 in the patent, asphere |
| 10 | -0.907 | 0.242 | 1.636 / 23.972 | 9 in the patent, element 5, asphere |
| 11 | -1.071 | 0.03 | air | 10 in the patent, asphere |
| 12 | 2.549 | 0.742 | 1.804 / 46.583 | 11 in the patent, element 6, asphere |
| 13 | 1.414 | 0.776 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.8426 | -1.5085E-01 | 2.1451E-01 | -2.6705E-01 | 1.563E-01 | 9.943E-02 | -1.2821E-01 | 2.4649E-02 |
| 3 | -4.3427 | -2.3383E-01 | 2.4768E-01 | -7.5939E-02 | -2.3423E-01 | 2.179E-01 | 4.1131E-01 | -4.0364E-01 |
| 4 | 1.6866 | -2.2462E-01 | 2.1534E-01 | -1.0543E-01 | -3.639E-01 | 1.1961E-01 | 6.1343E-01 | -5.2701E-01 |
| 5 | 0 | 1.5395E-02 | 2.4721E-01 | -3.5744E-01 | 7.0309E-02 | 1.5725E-02 | -1.3891E-03 | -3.0517E-02 |
| 6 | 1.9388 | -5.7197E-02 | 2.7549E-03 | -2.0826E-02 | -7.888E-02 | 5.9673E-02 | 3.1125E-02 | -9.6445E-02 |
| 7 | 0 | -6.3067E-02 | 3.3068E-02 | -1.6126E-01 | 1.5287E-01 | -2.6575E-02 | -5.0713E-02 | 2.4461E-04 |
| 8 | 0 | -5.2932E-02 | 2.7402E-03 | -8.4921E-02 | 2.529E-03 | 3.7593E-02 | -5.5501E-02 | 2.771E-02 |
| 9 | 5.5991 | -7.9196E-03 | 1.4432E-02 | 2.1537E-04 | -3.1936E-02 | 2.1719E-03 | 8.0639E-03 | 1.6268E-03 |
| 10 | -5.2638 | -1.0003E-01 | 2.6269E-02 | -4.1047E-02 | 5.0778E-03 | 7.8965E-03 | -1.0015E-02 | 5.9679E-03 |
| 11 | -4.6419 | -1.6729E-02 | -3.6264E-02 | 6.7923E-03 | 3.3769E-03 | 1.8579E-03 | 6.906E-04 | -4.447E-04 |
| 12 | -29.366 | -1.0776E-01 | 1.4687E-02 | 6.818E-04 | 2.0848E-04 | -3.4942E-05 | -2.7598E-05 | 5.0641E-06 |
| 13 | -9.2991 | -5.2562E-02 | 1.0778E-02 | -1.8591E-03 | 1.298E-04 | 1.8929E-06 | -1.6805E-07 | -8.8467E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.41 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
