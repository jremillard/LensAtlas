# Miniature camera lens, 6 elements, 3.794 mm, f/2.1

- lens: US10558016B2/embodiment-3
- source: US10558016B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.794
- f_number: 2.1
- half_field_deg: 38.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.794 mm at f/2.1, with a half field of
38.19 degrees.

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
- Half field: 38.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.465 | 0.24 | 1.651 / 21.51 | 1 in the patent, element 1, asphere |
| 3 | 1.447 | 0.045 | air | 2 in the patent, asphere |
| 4 | 1.429 | 0.46 | 1.5533 / 71.68 | 3 in the patent, element 2, asphere |
| 5 | 29.403 | 0.618 | air | 4 in the patent, asphere |
| 6 | 5.653 | 0.329 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 3.795 | 0.346 | air | 6 in the patent, asphere |
| 8 | -2.368 | 0.569 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.568 | 0.03 | air | 8 in the patent, asphere |
| 10 | 1.854 | 0.313 | 1.729 / 54.04 | 9 in the patent, element 5, asphere |
| 11 | 2.406 | 0.965 | air | 10 in the patent, asphere |
| 12 | -7.462 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 3.035 | 0.182 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -28.413 | 7.016E-02 | -9.8285E-02 | -1.1683E-02 | 1.0718E-01 | -4.7992E-02 | -7.8409E-02 | 6.1011E-02 |
| 3 | -14.309 | -2.9158E-02 | 1.163E-02 | -5.3133E-02 | 9.7008E-02 | -2.4324E-02 | -8.8149E-02 | 5.5499E-02 |
| 4 | -11 | -2.4109E-02 | 7.2227E-02 | -2.9226E-02 | -3.7077E-03 | 5.856E-03 | 2.6481E-02 | -3.4293E-02 |
| 5 | -100 | -5.7206E-02 | 1.6211E-02 | -1.2398E-04 | -1.3998E-02 | 3.2638E-02 | -1.3616E-03 | -2.2513E-02 |
| 6 | 4.1658 | -1.7931E-01 | -3.5187E-02 | 4.2494E-02 | -2.717E-02 | 1.15E-02 | 2.8744E-02 | -2.0185E-02 |
| 7 | 3.0802 | -1.2283E-01 | -7.7428E-03 | -1.3866E-02 | 9.2511E-03 | 4.3717E-03 | 1.4564E-03 | -1.6634E-03 |
| 8 | 0.64173 | 1.7185E-01 | -7.1196E-02 | -9.3053E-03 | -1.8938E-03 | 4.6479E-03 | 3.329E-03 | -1.4177E-03 |
| 9 | -3.0668 | -4.0597E-02 | 1.269E-02 | 2.4665E-04 | -4.4691E-03 | 2.5702E-04 | 9.0679E-04 | -7.7295E-05 |
| 10 | -0.2256 | -8.0788E-02 | 8.4664E-03 | -8.9315E-04 | -8.4415E-04 | 1.5097E-04 | 1.3313E-05 | -6.3646E-06 |
| 11 | -0.8612 | -4.8941E-02 | 7.5143E-03 | -7.7877E-04 | 8.28E-05 | -5.8192E-07 | -6.6225E-06 | 9.2311E-07 |
| 12 | 8.7828 | -1.0134E-01 | 2.5447E-02 | 1.3355E-03 | -4.0815E-04 | -4.2189E-05 | -1.4767E-06 | 1.3866E-06 |
| 13 | -12.401 | -5.682E-02 | 1.3221E-02 | -1.1875E-03 | -2.362E-05 | 5.0767E-06 | -1.3768E-08 | -4.243E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.794 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.19 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
