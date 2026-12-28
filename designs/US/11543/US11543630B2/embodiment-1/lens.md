# Miniature camera lens, 5 elements, 2.802 mm, f/2.23

- lens: US11543630B2/embodiment-1
- source: US11543630B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.802
- f_number: 2.23
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.802 mm at f/2.23, with a half
field of 44.1 degrees.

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
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.199 | air | stop in the patent, stop |
| 2 | 0.932 | 0.393 | 1.545 / 55.81 | 1 in the patent, element 1, asphere |
| 3 | 2.441 | 0.055 | air | 2 in the patent, asphere |
| 4 | 36.266 | 0.19 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 7.026 | 0.23 | air | 4 in the patent, asphere |
| 6 | 5.273 | 0.19 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 4.466 | 0.355 | air | 6 in the patent, asphere |
| 8 | -2.833 | 0.451 | 1.545 / 55.81 | 7 in the patent, element 4, asphere |
| 9 | -0.822 | 0.224 | air | 8 in the patent, asphere |
| 10 | -4.978 | 0.239 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | 1.022 | 0.281 | air | 10 in the patent, asphere |
| 12 | infinity | 0.11 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.467 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.4464 | -2.141E-01 | 4.1144E+00 | -3.4144E+01 | 1.5078E+02 | -3.7351E+02 | 4.679E+02 | -2.3521E+02 |
| 3 | -7.0047 | -5.4981E-01 | 3.1813E+00 | -4.8203E+01 | 3.1429E+02 | -1.0143E+03 | 1.6305E+03 | -1.0495E+03 |
| 4 | -103.3 | -2.8722E-01 | -1.0402E+00 | 1.7274E+01 | -7.5315E+01 | 2.4642E+02 | -4.9266E+02 | 4.1395E+02 |
| 5 | 88.175 | -2.1972E-01 | 6.2125E+00 | -7.1355E+01 | 5.9871E+02 | -2.6249E+03 | 5.7487E+03 | -4.9596E+03 |
| 6 | -57.854 | -6.618E-01 | 1.8874E+00 | -1.3571E+01 | 7.0902E+01 | -2.1509E+02 | 3.5231E+02 | -2.414E+02 |
| 7 | -71.521 | -3.3313E-01 | -7.0607E-01 | 5.9713E+00 | -2.2809E+01 | 4.7836E+01 | -4.9546E+01 | 1.9747E+01 |
| 8 | 4.6138 | -7.6786E-02 | -6.1047E-02 | -5.9345E-02 | 6.0939E-01 | -3.2954E+00 | 4.5523E+00 | -1.8071E+00 |
| 9 | -0.79769 | 5.5451E-01 | -1.1856E+00 | 2.7144E+00 | -3.8039E+00 | 3.068E+00 | -1.3352E+00 | 2.4214E-01 |
| 10 | -0.11944 | -3.1047E-01 | 4.0559E-01 | -2.3167E-01 | 7.2429E-02 | -1.2869E-02 | 1.2326E-03 | -4.9887E-05 |
| 11 | -10.276 | -2.2013E-01 | 1.9099E-01 | -1.1629E-01 | 4.5494E-02 | -1.0789E-02 | 1.377E-03 | -7.1289E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.802 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.1 deg | 2.92 | mm | 0.0584 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
