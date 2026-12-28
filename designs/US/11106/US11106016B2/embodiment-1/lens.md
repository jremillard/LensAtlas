# Miniature camera lens, 6 elements, 3.675 mm, f/2

- lens: US11106016B2/embodiment-1
- source: US11106016B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.675
- f_number: 2
- half_field_deg: 38.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising sixth lenses of -+++-+ refractive powers". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.675 mm at f/2, with a half field of 38.84 degrees.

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
- Half field: 38.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.507 | 0.212 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.181 | 0.057 | air | 2 in the patent, asphere |
| 4 | 1.583 | 0.553 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 10.353 | 0.148 | air | 4 in the patent, asphere |
| 6 | 2.203 | 0.24 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | 3.195 | 0.455 | air | 6 in the patent, asphere |
| 8 | -4.405 | 0.363 | 1.702 / 41.239 | 7 in the patent, element 4, asphere |
| 9 | -2.433 | 0.315 | air | 8 in the patent, asphere |
| 10 | -0.722 | 0.221 | 1.717 / 29.518 | 9 in the patent, element 5, asphere |
| 11 | -1.072 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.482 | 0.96 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.468 | 0.836 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.95521 | -1.0863E-01 | 2.8614E-02 | -6.6394E-02 | -2.8603E-02 | 1.0136E-02 | 1.5013E-01 | -1.1288E-01 |
| 3 | -1.6188 | -1.1625E-01 | 2.031E-01 | -2.7121E-01 | -2.2981E-01 | 3.0361E-01 | 3.5869E-01 | -3.6125E-01 |
| 4 | 1.0656 | -1.1879E-01 | 1.9044E-01 | -1.9476E-01 | -2.5553E-01 | 1.3971E-01 | 4.2793E-01 | -3.1301E-01 |
| 5 | -47.622 | -1.6595E-01 | 1.2805E-01 | -7.5443E-02 | 6.2053E-02 | -2.3401E-02 | -1.6159E-01 | 1.7836E-01 |
| 6 | -0.87045 | -1.759E-01 | -9.9949E-03 | -2.1945E-02 | 9.8494E-02 | -4.8524E-02 | -2.6927E-01 | 2.456E-01 |
| 7 | 2.5308 | -7.6362E-02 | -1.0638E-01 | -1.0039E-02 | 1.0704E-01 | -1.1209E-01 | -8.901E-02 | 9.993E-02 |
| 8 | 0 | -1.2922E-01 | 1.0533E-02 | -6.7227E-02 | -1.3033E-02 | 2.7271E-02 | 3.2523E-03 | 1.3562E-02 |
| 9 | 3.5176 | -1.0972E-01 | 1.9513E-02 | 1.5311E-02 | -2.1327E-02 | 3.1528E-03 | 1.0807E-02 | 1.7189E-02 |
| 10 | -4.4721 | -1.0156E-01 | -1.0858E-02 | -3.4794E-02 | 6.0099E-03 | 1.4096E-02 | -4.7001E-03 | -2.3978E-03 |
| 11 | -5.5255 | -2.3398E-03 | -2.8727E-02 | 5.6905E-03 | 9.199E-04 | 8.4896E-04 | 3.4376E-04 | -1.6E-04 |
| 12 | -12.946 | -1.0348E-01 | 1.9459E-02 | 1.6091E-05 | -2.0197E-05 | -2.6931E-05 | -2.1098E-05 | 4.4225E-06 |
| 13 | -6.2998 | -4.2627E-02 | 8.6175E-03 | -1.5092E-03 | 1.2456E-04 | -2.9954E-06 | -4.5418E-07 | 8.3696E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.675 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.84 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
