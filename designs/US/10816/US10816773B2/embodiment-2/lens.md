# Miniature camera lens, 6 elements, 3.617 mm, f/2.05

- lens: US10816773B2/embodiment-2
- source: US10816773B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.617
- f_number: 2.05
- half_field_deg: 38.72
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.617 mm at f/2.05, with a half field
of 38.72 degrees.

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
- Half field: 38.715 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.692 | 0.215 | 1.923 / 18.9 | 1 in the patent, element 1, asphere |
| 3 | 1.282 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.343 | 0.579 | 1.544 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 28.941 | 0.151 | air | 4 in the patent, asphere |
| 6 | 2.588 | 0.22 | 1.661 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.598 | 0.397 | air | 6 in the patent, asphere |
| 8 | -3.788 | 0.329 | 1.535 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.278 | 0.353 | air | 8 in the patent, asphere |
| 10 | -0.903 | 0.27 | 1.671 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.109 | 0.035 | air | 10 in the patent, asphere |
| 12 | 2.4 | 1.049 | 1.755 / 52.32 | 11 in the patent, element 6, asphere |
| 13 | 1.62 | 0.757 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.80699 | -1.2024E-01 | 4.2154E-02 | -6.7777E-02 | -5.2002E-03 | -2.1505E-03 | 8.5085E-02 | -5.6941E-02 |
| 3 | -2.5954 | -1.4539E-01 | 1.2831E-01 | -1.0972E-01 | -1.9923E-01 | 2.1506E-01 | 1.9667E-01 | -2.1626E-01 |
| 4 | 0.43195 | -2.1556E-01 | 2.0556E-01 | -1.6207E-01 | -1.6366E-01 | 1.287E-01 | 2.505E-01 | -2.6763E-01 |
| 5 | 0 | -1.405E-01 | 1.7493E-01 | -1.5689E-01 | 1.4478E-02 | 3.9671E-02 | -8.6111E-02 | 3.7532E-02 |
| 6 | -5.3091 | -2.0633E-01 | 2.043E-03 | 2.251E-02 | 1.069E-02 | -7.8715E-02 | -1.1296E-01 | 2.0922E-01 |
| 7 | -6.1069 | -1.071E-01 | -7.1792E-02 | 5.4511E-02 | 6.7862E-02 | -1.1305E-01 | -1.046E-01 | 1.6251E-01 |
| 8 | 0 | -1.6073E-01 | -1.4621E-02 | -6.4295E-02 | 3.4407E-02 | 3.9771E-02 | -3.5392E-02 | -5.8276E-03 |
| 9 | 2.9587 | -1.2149E-01 | 3.8401E-02 | 2.2178E-02 | -4.9192E-03 | 1.8599E-02 | 3.0889E-02 | -1.399E-02 |
| 10 | -4.2681 | -6.3845E-02 | -9.8598E-03 | -2.4986E-03 | 1.0413E-02 | -1.2732E-03 | -8.6556E-03 | 2.0176E-03 |
| 11 | -3.3629 | -2.0677E-04 | -2.3665E-02 | 4.4293E-03 | 1.1428E-03 | 5.915E-04 | 3.0108E-04 | -1.5329E-04 |
| 12 | -19.479 | -8.7696E-02 | 1.7506E-02 | 1.3082E-04 | -1.4822E-04 | -2.7187E-05 | -6.6554E-06 | 1.7578E-06 |
| 13 | -8.54 | -3.9637E-02 | 8.1398E-03 | -1.2788E-03 | 7.702E-05 | -1.8417E-07 | 2.1421E-07 | -4.0797E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.617 | mm | 0.0145 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.715 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
