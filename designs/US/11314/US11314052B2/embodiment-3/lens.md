# Miniature camera lens, 6 elements, 3.919 mm, f/2.1

- lens: US11314052B2/embodiment-3
- source: US11314052B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.919
- f_number: 2.1
- half_field_deg: 39.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.919 mm at f/2.1, with a half field of
39.41 degrees.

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
- Half field: 39.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop in the patent, stop |
| 2 | 7.941 | 0.235 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | -8.208 | 0.03 | air | 2 in the patent, asphere |
| 4 | 2.632 | 0.631 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -24.393 | 0.04 | air | 4 in the patent, asphere |
| 6 | 72.11 | 0.22 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 2.911 | 0.338 | air | 6 in the patent, asphere |
| 8 | 4.009 | 0.253 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 6.09 | 0.513 | air | 8 in the patent, asphere |
| 10 | -4.169 | 0.438 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.264 | 0.516 | air | 10 in the patent, asphere |
| 12 | -2.046 | 0.4 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 2.929 | 0.677 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.3842E-01 | 1.8071E-01 | -3.2629E-02 | -3.2656E-03 | -3.7657E-03 | -4.3633E-02 | 3.5317E-02 |
| 3 | 0 | 1.9069E-02 | 1.2613E-01 | 3.8551E-02 | -8.7913E-02 | -8.3792E-03 | 2.3771E-02 | 1.372E-02 |
| 4 | 1.895 | 1.3389E-01 | -4.2539E-02 | 1.231E-02 | -3.8091E-02 | -2.3719E-02 | 4.4438E-02 | -3.0075E-02 |
| 5 | 0 | -1.1704E-01 | 1.4322E-01 | -1.8807E-01 | 1.4543E-02 | 5.6687E-02 | 1.0541E-02 | -2.5243E-02 |
| 6 | 0 | -5.2528E-02 | 1.9058E-01 | -2.1359E-01 | -2.199E-02 | 6.8345E-02 | 1.2979E-01 | -8.2812E-02 |
| 7 | -1.6815 | 3.0806E-02 | 5.3228E-02 | 5.3929E-02 | -5.6305E-02 | -1.7256E-01 | 2.7355E-01 | -4.3902E-02 |
| 8 | 1.479 | -1.2299E-01 | 3.1923E-02 | 1.3574E-02 | -3.2384E-02 | 1.1446E-02 | 2.7637E-02 | -2.4266E-02 |
| 9 | 3.12 | -9.8439E-02 | 1.7922E-02 | -2.6705E-02 | 2.899E-02 | 2.8236E-03 | -6.1558E-04 | -3.0578E-03 |
| 10 | 6.8715 | 1.1297E-02 | -2.9792E-02 | 3.8321E-02 | -4.429E-02 | 1.8472E-02 | -6.3672E-04 | -4.0938E-04 |
| 11 | -3.9135 | -3.884E-02 | 2.8689E-02 | 1.3732E-02 | -1.2298E-02 | 1.7576E-03 | 3.1102E-04 | -7.3602E-05 |
| 12 | -13.649 | -9.5591E-02 | 4.1313E-02 | -7.5597E-03 | 6.7013E-04 | -1.0251E-05 | -3.6599E-06 | 2.8915E-07 |
| 13 | -12.745 | -6.7113E-02 | 2.408E-02 | -6.4858E-03 | 8.438E-04 | -1.9648E-05 | -7.927E-06 | 7.0249E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.919 | mm | 0.0157 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.41 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
