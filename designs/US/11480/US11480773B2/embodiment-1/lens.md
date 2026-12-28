# Miniature camera lens, 5 elements, 3.681 mm, f/2.25

- lens: US11480773B2/embodiment-1
- source: US11480773B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.681
- f_number: 2.25
- half_field_deg: 40.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including five lenses of +−++− refractive powers". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.681 mm at f/2.25, with a half field of 40.01 degrees.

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
- Half field: 40.005 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.231 | air | stop in the patent, stop |
| 2 | 1.304 | 0.532 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 6.96 | 0.09 | air | 2 in the patent, asphere |
| 4 | -42.467 | 0.23 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 4.896 | 0.247 | air | 4 in the patent, asphere |
| 6 | 8.422 | 0.4 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 8.813 | 0.488 | air | 6 in the patent, asphere |
| 8 | -5.23 | 0.645 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -1.014 | 0.195 | air | 8 in the patent, asphere |
| 10 | -6.247 | 0.391 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 1.171 | 0.3 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.611 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.18817 | -4.1581E-02 | 4.0679E-01 | -2.4008E+00 | 7.2502E+00 | -1.246E+01 | 1.1027E+01 | -4.0258E+00 |
| 3 | -2.6727 | -1.7908E-01 | 6.7376E-01 | -3.6685E+00 | 1.2673E+01 | -2.5059E+01 | 2.5451E+01 | -1.0425E+01 |
| 4 | 71.034 | -9.8509E-02 | 6.3615E-01 | -8.9234E-01 | 1.1769E+00 | -1.2464E+00 | 8.1813E-01 | -1.5232E-01 |
| 5 | 34.248 | -1.4183E-01 | 1.5683E+00 | -7.2804E+00 | 2.3852E+01 | -4.4961E+01 | 4.4564E+01 | -1.7975E+01 |
| 6 | -12.93 | -2.859E-01 | 6.6172E-01 | -3.9679E+00 | 1.4727E+01 | -3.115E+01 | 3.4653E+01 | -1.5848E+01 |
| 7 | 54.789 | -1.3298E-01 | -1.3786E-01 | 5.2093E-01 | -8.6492E-01 | 7.8151E-01 | -3.2305E-01 | 3.9431E-02 |
| 8 | 8.7548 | -7.5823E-04 | -4.0906E-02 | 2.5713E-02 | -1.2914E-02 | 1.6123E-02 | -7.6986E-03 | 1.1641E-03 |
| 9 | -0.96195 | 3.5422E-01 | -4.6759E-01 | 4.3385E-01 | -2.2902E-01 | 6.8481E-02 | -1.0873E-02 | 7.1335E-04 |
| 10 | 4.47 | -3.0305E-02 | -1.4613E-01 | 1.9201E-01 | -1.0531E-01 | 3.0182E-02 | -4.4288E-03 | 2.6278E-04 |
| 11 | -7.3539 | -1.1156E-01 | 5.5868E-02 | -2.2055E-02 | 5.9575E-03 | -1.0381E-03 | 9.953E-05 | -3.8577E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.681 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.005 deg | 3.254 | mm | 0.0651 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
