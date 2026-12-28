# Miniature camera lens, 6 elements, 3.635 mm, f/1.79

- lens: US11262535B2/embodiment-2
- source: US11262535B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.635
- f_number: 1.79
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.635 mm at f/1.79, with a half field
of 38 degrees.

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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.252 | air | stop in the patent, stop |
| 2 | 2.024 | 0.603 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 2.853 | 0.282 | air | 2 in the patent, asphere |
| 4 | 35.922 | 0.227 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 3.592 | 0.037 | air | 4 in the patent, asphere |
| 6 | 2.737 | 0.703 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -6.423 | 0.095 | air | 6 in the patent, asphere |
| 8 | 1.992 | 0.344 | 1.615 / 25.92 | 7 in the patent, element 4, asphere |
| 9 | 2.465 | 0.666 | air | 8 in the patent, asphere |
| 10 | 4.248 | 0.727 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 4.925 | 0.564 | air | 10 in the patent, asphere |
| 12 | 2.535 | 0.293 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.307 | 0.414 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.003 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.094762 | -8.1643E-03 | 1.6853E-02 | -4.9027E-02 | 7.4021E-02 | -4.7869E-02 | -7.3255E-03 | 3.0013E-02 |
| 3 | 4.3109 | -3.171E-02 | -1.061E-01 | 6.0814E-01 | -2.2908E+00 | 4.9997E+00 | -6.5734E+00 | 5.0861E+00 |
| 4 | 0.29504 | -1.1499E-01 | 1.181E-01 | -3.4159E-01 | 5.7574E-01 | -6.3593E-01 | 4.31E-01 | -1.5986E-01 |
| 5 | 1.8957 | -2.8161E-01 | 6.9475E-01 | -1.8849E+00 | 3.968E+00 | -6.0786E+00 | 6.4014E+00 | -4.3387E+00 |
| 6 | 2.9201 | -2.7995E-01 | 6.5768E-01 | -1.7145E+00 | 3.3881E+00 | -4.8381E+00 | 4.6851E+00 | -2.8958E+00 |
| 7 | 21.619 | -2.9277E-01 | 4.4329E-01 | -4.3311E-01 | 4.1229E-02 | 5.2899E-01 | -7.7839E-01 | 5.5045E-01 |
| 8 | -0.20315 | -2.1885E-01 | 3.2779E-01 | -3.6087E-01 | 2.9536E-01 | -1.8213E-01 | 8.0673E-02 | -2.3834E-02 |
| 9 | 0.46254 | 1.565E-02 | -1.0129E-01 | 2.1728E-01 | -2.5138E-01 | 1.7824E-01 | -8.1061E-02 | 2.3022E-02 |
| 10 | -53.471 | 6.618E-02 | -1.3021E-01 | 1.2167E-01 | -8.8851E-02 | 4.3315E-02 | -1.3313E-02 | 2.3743E-03 |
| 11 | 1.8421 | 2.9857E-02 | -4.3203E-02 | 2.4946E-02 | -1.0606E-02 | 3.1441E-03 | -6.038E-04 | 6.9072E-05 |
| 12 | -0.63956 | -2.2741E-01 | 7.5548E-02 | -4.3575E-03 | -4.4255E-03 | 1.6034E-03 | -2.7081E-04 | 2.5591E-05 |
| 13 | -0.89068 | -2.5083E-01 | 1.1335E-01 | -3.8993E-02 | 9.4748E-03 | -1.5852E-03 | 1.7546E-04 | -1.2066E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.5318E-02 | 2.433E-03 |
| 3 | -2.1158E+00 | 3.6301E-01 |
| 4 | 2.8252E-02 | -1.6877E-03 |
| 5 | 1.6946E+00 | -2.8887E-01 |
| 6 | 1.0243E+00 | -1.5664E-01 |
| 7 | -2.0343E-01 | 3.165E-02 |
| 8 | 4.1929E-03 | -3.3371E-04 |
| 9 | -3.6701E-03 | 2.4461E-04 |
| 10 | -2.2113E-04 | 8.2837E-06 |
| 11 | -4.1087E-06 | 8.9104E-08 |
| 12 | -1.2997E-06 | 2.7644E-08 |
| 13 | 4.6132E-07 | -7.4464E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.635 | mm | 0.0145 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38 deg | 2.88 | mm | 0.0576 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
