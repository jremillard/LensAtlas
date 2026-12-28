# Miniature camera lens, 6 elements, 4.091 mm, f/2.2

- lens: US10495852B2/embodiment-1
- source: US10495852B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.091
- f_number: 2.2
- half_field_deg: 43.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.091 mm at f/2.2, with a half field of
43.41 degrees.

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
- Half field: 43.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop in the patent, stop |
| 2 | 1.996 | 0.433 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.197 | 0.04 | air | 2 in the patent, asphere |
| 4 | 4.761 | 0.215 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.649 | 0.48 | air | 4 in the patent, asphere |
| 6 | -4.28 | 0.21 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -17.5 | 0.087 | air | 6 in the patent, asphere |
| 8 | 4.592 | 0.345 | 1.7292 / 54.68 | 7 in the patent, element 4, asphere |
| 9 | 20.948 | 0.794 | air | 8 in the patent, asphere |
| 10 | 26.743 | 0.582 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | -2.834 | 0.92 | air | 10 in the patent, asphere |
| 12 | -1.872 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.742 | 0.135 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0049929 | -1.511E-03 | -1.7561E-02 | -3.9231E-04 | -6.8706E-03 | -1.9439E-02 | 1.0972E-02 | -1.6037E-04 |
| 3 | -0.35476 | -8.0153E-02 | 2.3611E-02 | 1.1124E-02 | -1.4584E-02 | -3.6157E-03 | -2.3148E-03 | 3.1318E-03 |
| 4 | -35.276 | -2.7299E-02 | 3.3697E-02 | 3.4425E-02 | 1.2846E-02 | -6.8175E-03 | -5.9568E-03 | 2.5933E-03 |
| 5 | 0 | -1.0411E-02 | 1.4751E-02 | 2.7245E-02 | -4.6675E-03 | -1.23E-04 | 7.9344E-03 | 7.1843E-04 |
| 6 | 10.984 | -3.6169E-02 | -3.8471E-02 | 6.9837E-03 | 1.1219E-02 | -1.4129E-02 | -4.9368E-03 | 1.7388E-02 |
| 7 | 196.16 | -7.6096E-02 | 1.6295E-02 | 9.3365E-03 | -1.2522E-02 | 7.3048E-03 | -1.8528E-03 | 1.4254E-03 |
| 8 | 0 | -9.2549E-02 | 4.4172E-02 | -4.7038E-03 | -1.0124E-03 | 4.2197E-04 | 1.3173E-04 | -1.0429E-04 |
| 9 | 0 | -5.4314E-02 | 8.2947E-03 | 8.0913E-04 | 3.0962E-03 | -4.7016E-04 | 7.6031E-05 | -8.2622E-05 |
| 10 | 0 | -1.1751E-02 | 5.4826E-03 | -3.0643E-03 | 3.7403E-04 | 1.2195E-05 | 1.5002E-06 | -7.2204E-07 |
| 11 | -0.22208 | 1.7465E-02 | 5.0067E-03 | -1.8474E-03 | 2.6092E-04 | -6.1568E-06 | -8.4014E-07 | -3.3499E-08 |
| 12 | -3.4503 | -4.2101E-02 | 7.7246E-03 | 1.0535E-04 | -6.3644E-05 | -5.4689E-06 | 1.3076E-06 | -5.688E-08 |
| 13 | 3.3862 | -3.1532E-02 | 3.2915E-03 | -1.9848E-04 | 6.9586E-06 | -5.0163E-06 | 7.9991E-07 | -3.9511E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.091 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.41 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
