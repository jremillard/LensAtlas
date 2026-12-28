# Miniature camera lens, 6 elements, 3.521 mm, f/2

- lens: US10761301B2/embodiment-1
- source: US10761301B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.521
- f_number: 2
- half_field_deg: 39.62
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.521 mm at f/2, with a half field of
39.62 degrees.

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
- Half field: 39.615 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 2.104 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.429 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.525 | 0.548 | 1.713 / 53.867 | 3 in the patent, element 2, asphere |
| 5 | 10.392 | 0.228 | air | 4 in the patent, asphere |
| 6 | 4.553 | 0.221 | 1.661 / 20.373 | 5 in the patent, element 3, asphere |
| 7 | 4.678 | 0.264 | air | 6 in the patent, asphere |
| 8 | -4.263 | 0.563 | 1.713 / 53.867 | 7 in the patent, element 4, asphere |
| 9 | -2.386 | 0.313 | air | 8 in the patent, asphere |
| 10 | -1.048 | 0.326 | 1.671 / 19.243 | 9 in the patent, element 5, asphere |
| 11 | -1.315 | 0.035 | air | 10 in the patent, asphere |
| 12 | 2.326 | 0.866 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.411 | 0.777 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6752 | -1.4411E-01 | 6.165E-02 | -2.3118E-02 | -6.5468E-02 | 2.5746E-02 | 9.5124E-02 | -6.7316E-02 |
| 3 | -6.0121 | -1.3767E-01 | 1.6889E-01 | -7.6993E-02 | -2.3712E-01 | 1.1744E-01 | 3.0937E-01 | -2.4091E-01 |
| 4 | 0.62163 | -1.9026E-01 | 2.6198E-01 | -1.4762E-01 | -1.8111E-01 | 8.6428E-02 | 2.5461E-01 | -2.3071E-01 |
| 5 | -37.628 | -3.9568E-02 | 4.0297E-02 | 1.8083E-02 | -7.3085E-02 | -1.6542E-02 | -8.9343E-02 | 7.7735E-02 |
| 6 | 10.506 | -1.7479E-01 | -1.1688E-02 | 1.8583E-02 | 4.5151E-02 | -1.5963E-01 | -1.4043E-01 | 2.6174E-01 |
| 7 | -2.9993 | -1.2604E-01 | -2.5723E-04 | 3.0703E-02 | 2.466E-02 | -4.8929E-02 | -6.5962E-02 | 1.3682E-01 |
| 8 | 0 | -1.1972E-01 | 6.6044E-03 | 2.1206E-03 | -3.5565E-03 | 2.2889E-02 | 1.5808E-02 | -2.0957E-02 |
| 9 | 2.0032 | -8.096E-02 | 3.9754E-02 | 1.4158E-02 | -4.6108E-03 | 1.0854E-04 | 4.4126E-03 | -2.4412E-04 |
| 10 | -4.7197 | -6.0436E-02 | 1.833E-02 | -1.2358E-02 | -4.3771E-03 | 5.7559E-04 | 2.0244E-04 | -1.4587E-04 |
| 11 | -4.0323 | 4.1856E-02 | -2.9576E-02 | 3.0228E-03 | 1.3864E-03 | 3.2645E-04 | 3.2531E-05 | -1.0193E-04 |
| 12 | -16.515 | -1.1485E-01 | 2.1412E-02 | -1.0236E-04 | -5.0466E-05 | -3.8311E-06 | -1.159E-05 | -3.0879E-07 |
| 13 | -6.721 | -4.9884E-02 | 1.0905E-02 | -1.9823E-03 | 1.6244E-04 | -4.8553E-06 | -3.3965E-07 | 3.7078E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.521 | mm | 0.0141 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.615 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
