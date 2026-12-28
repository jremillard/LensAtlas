# Miniature camera lens, 6 elements, 4.338 mm, f/2.1

- lens: US10775591B2/embodiment-3
- source: US10775591B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.338
- f_number: 2.1
- half_field_deg: 38.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.338 mm at f/2.1, with a half field of
38.99 degrees.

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
- Half field: 38.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.224 | air | stop in the patent, stop |
| 2 | 2.174 | 0.266 | 1.628 / 38 | 1 in the patent, element 1, asphere |
| 3 | 3.213 | 0.05 | air | 2 in the patent, asphere |
| 4 | 3.806 | 0.643 | 1.4739 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 15.102 | 0.103 | air | 4 in the patent, asphere |
| 6 | 9.85 | 0.248 | 1.5762 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 5.701 | 0.401 | air | 6 in the patent, asphere |
| 8 | 10.36 | 0.326 | 2.0978 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -13.941 | 0.492 | air | 8 in the patent, asphere |
| 10 | -2.261 | 0.326 | 2.0994 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -2.834 | 0.887 | air | 10 in the patent, asphere |
| 12 | 2.49 | 0.719 | 1.6797 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.314718 | 0.492 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.188 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.1288 | -8.506335E-03 | -6.51483E-03 | -9.200365E-03 | 6.145246E-03 | -8.140678E-03 | 4.232052E-03 | -2.693159E-03 |
| 3 | 6.2427 | -4.70061E-04 | -3.3230587E-02 | 3.8357493E-02 | 1.1538845E-02 | -9.606951E-03 | 1.26792E-04 | -1.1326399E-02 |
| 4 | 4.2841 | 1.2082198E-02 | -2.3753751E-02 | 2.4294915E-02 | 4.6153404E-02 | -2.5495455E-02 | -4.232856E-03 | -1.583495E-03 |
| 5 | -28.227 | -7.5143844E-02 | 1.3004527E-02 | -1.2600217E-01 | 7.4409901E-02 | 2.4191536E-02 | -8.85307E-03 | -2.592673E-03 |
| 6 | 18.157 | -1.2950266E-01 | 5.504332E-03 | -3.5507517E-02 | -2.3923586E-02 | 8.7500567E-02 | -3.1920635E-02 | 6.97478E-04 |
| 7 | -78.699 | -3.2517676E-02 | 3.9772605E-02 | -1.5066102E-01 | 1.8601392E-01 | -1.1899347E-01 | 3.5676443E-02 | -2.475299E-03 |
| 8 | 61.585 | 2.8391293E-02 | -3.7189236E-02 | 6.8255863E-02 | -5.9447381E-02 | -5.168457E-03 | 2.5107034E-02 | -9.997536E-03 |
| 9 | -822.98 | 5.749497E-02 | -6.0697109E-02 | 1.1964689E-01 | -1.0575996E-01 | 3.794662E-02 | -6.979788E-03 | 8.26189E-04 |
| 10 | -1.633 | 2.0072453E-01 | -2.8077264E-01 | 3.8689094E-01 | -4.354756E-01 | 3.0696947E-01 | -1.1612085E-01 | 1.73527E-02 |
| 11 | -38.004 | -7.5572845E-02 | 2.0925141E-01 | -2.6043941E-01 | 1.7379708E-01 | -6.5514086E-02 | 1.27E-02 | -9.67E-04 |
| 12 | -0.85725 | -7.5572845E-02 | 2.9161077E-02 | -3.476363E-03 | -1.73989E-05 | 3.36E-05 | 8.79E-07 | -3.19E-07 |
| 13 | -3.2931 | -1.287904E-01 | 1.6441515E-02 | -2.740893E-03 | 1.76619E-04 | 2.93E-06 | -5.76E-07 | 4.91E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.338 | mm | 0.0174 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.99 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
