# Miniature camera lens, 6 elements, 3.966 mm, f/2

- lens: US11204485B2/embodiment-3
- source: US11204485B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.966
- f_number: 2
- half_field_deg: 37.66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.966 mm at f/2, with a half field of
37.66 degrees.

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
- Half field: 37.655 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.284 | air | stop in the patent, stop |
| 2 | 1.834 | 0.54 | 1.5462 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 1.87 | 0.103 | air | 2 in the patent, asphere |
| 4 | 1.741 | 0.258 | 1.669 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.618 | 0.196 | air | 4 in the patent, asphere |
| 6 | 3.993 | 0.462 | 1.5462 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 3.682 | 0.025 | air | 6 in the patent, asphere |
| 8 | 3.297 | 0.39 | 1.5461 / 56.03 | 7 in the patent, element 4, asphere |
| 9 | -72.895 | 0.449 | air | 8 in the patent, asphere |
| 10 | 3.047 | 0.758 | 1.5462 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -26.386 | 0.67 | air | 10 in the patent, asphere |
| 12 | 8.544 | 0.575 | 1.5461 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 1.749 | 0.389 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5187 / 64.17 | 13 in the patent |
| 15 | infinity | 0.305 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.72311 | -2.4136E-02 | 1.1349E-02 | -4.9336E-02 | 9.2822E-02 | -8.0464E-02 | 2.7977E-02 | 1.1769E-03 |
| 3 | -15.682 | -4.2303E-02 | 8.3209E-03 | -7.6312E-02 | 1.4395E-01 | -4.5613E-02 | -2.3996E-02 | 2.0885E-02 |
| 4 | -4.3604 | -3.5244E-01 | 2.7665E-01 | -1.0535E-01 | -3.8359E-02 | 6.5831E-02 | 1.134E-02 | -3.4421E-02 |
| 5 | -5.7165 | -1.5436E-01 | 2.3538E-01 | -2.6274E-01 | 4.7932E-01 | -7.6479E-01 | 5.3077E-01 | -1.2383E-01 |
| 6 | -3.2693 | -6.8872E-02 | -5.9979E-02 | 1.5428E-01 | -2.6907E-01 | 2.7656E-01 | -3.9318E-01 | 2.678E-01 |
| 7 | -64.866 | -2.6221E-01 | -9.1128E-02 | 7.0766E-01 | -1.0091E+00 | 7.5336E-01 | -4.4755E-01 | 1.8828E-01 |
| 8 | 3.9643 | -4.7411E-01 | 2.7925E-01 | 6.4829E-02 | 9.7681E-02 | -5.0886E-01 | 3.995E-01 | -8.4399E-02 |
| 9 | 3408.5 | -1.9415E-01 | 3.318E-02 | 1.3062E-01 | -1.534E-01 | 7.7638E-02 | -2.4055E-02 | 1.6059E-03 |
| 10 | -31.938 | -1.3558E-02 | -8.8118E-02 | -2.7579E-02 | 1.3276E-01 | -1.0161E-01 | 3.3948E-02 | -4.3582E-03 |
| 11 | -217.3 | -5.2098E-02 | -6.209E-03 | -4.1677E-02 | 5.7107E-02 | -2.4215E-02 | 4.262E-03 | -2.4642E-04 |
| 12 | -1556.8 | -2.2353E-01 | 7.6195E-02 | 1.0064E-03 | -5.7818E-03 | 1.3065E-03 | -1.1152E-04 | 2.3064E-06 |
| 13 | -9.9502 | -1.1708E-01 | 7.0021E-02 | -2.4387E-02 | 5.4328E-03 | -7.6312E-04 | 6.0975E-05 | -2.0991E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.966 | mm | 0.0159 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.655 deg | 3.112 | mm | 0.0622 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but all 4 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.5187 is the glass or plastic with 1.51680 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
