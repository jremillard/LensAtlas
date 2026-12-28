# Miniature camera lens, 6 elements, 3.843 mm, f/2.03

- lens: US11215799B2/embodiment-1
- source: US11215799B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.843
- f_number: 2.03
- half_field_deg: 40.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.843 mm at f/2.03, with a half field
of 40.05 degrees.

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
- Half field: 40.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 1.741 | 0.24 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 1.882 | 0.09 | air | 2 in the patent, asphere |
| 4 | 2.649 | 0.667 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -4.175 | 0.038 | air | 4 in the patent, asphere |
| 6 | 4.54 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.937 | 0.533 | air | 6 in the patent, asphere |
| 8 | 10.092 | 0.315 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 6.435 | 0.389 | air | 8 in the patent, asphere |
| 10 | 8.439 | 0.605 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.204 | 0.224 | air | 10 in the patent, asphere |
| 12 | -2.686 | 0.517 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.542 | 0.744 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.822 | -1.0039E-02 | -3.4035E-02 | -4.7791E-03 | -2.262E-02 | -1.3511E-02 | 3.9352E-02 | -1.5339E-02 |
| 3 | -1.9976 | -1.2447E-02 | -2.4555E-02 | -4.3052E-02 | -2.1831E-03 | 1.5023E-02 | 2.6848E-03 | -1.1167E-03 |
| 4 | -0.041466 | 8.7797E-03 | 7.2027E-04 | -5.4587E-03 | 1.7306E-03 | 7.6087E-04 | 1.7553E-03 | -2.399E-03 |
| 5 | -62.787 | -3.5908E-02 | -1.745E-02 | 2.914E-02 | 5.8534E-04 | -8.5653E-03 | -6.0987E-03 | 2.9519E-03 |
| 6 | 0 | -6.432E-02 | 1.8281E-03 | 1.0304E-02 | -4.8498E-03 | 3.9937E-04 | 4.9437E-03 | -2.4708E-03 |
| 7 | -9.8725 | 2.5582E-02 | 2.5311E-03 | -6.4087E-03 | 2.0955E-03 | 7.8785E-03 | -3.9394E-03 | 2.4792E-03 |
| 8 | 0 | -1.4656E-01 | 4.5676E-02 | 2.0775E-03 | -1.5091E-02 | -3.3065E-04 | 5.5056E-03 | -2.6816E-03 |
| 9 | 0 | -1.8528E-01 | 5.3834E-02 | -1.1061E-02 | -1.3615E-03 | 1.1003E-03 | 2.5499E-04 | -3.8358E-05 |
| 10 | 0 | -7.7285E-02 | -3.943E-03 | 3.1369E-03 | 2.785E-04 | 6.7234E-05 | 2.2981E-05 | -1.1803E-05 |
| 11 | -4.2051 | -2.8933E-02 | 1.5555E-02 | -2.7325E-04 | -2.9499E-04 | -4.0836E-05 | -4.0611E-07 | 3.0677E-06 |
| 12 | 0 | 1.2957E-02 | 3.4954E-03 | 1.2295E-04 | -3.0339E-05 | -7.2393E-06 | -6.7068E-07 | 2.4826E-07 |
| 13 | -9.8797 | -2.836E-02 | 4.7581E-03 | -6.1285E-04 | 1.7285E-05 | 2.5376E-06 | -6.1674E-08 | -1.474E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.843 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.05 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
