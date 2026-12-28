# Miniature camera lens, 6 elements, 3.5 mm, f/1.8

- lens: US11372205B2/embodiment-2
- source: US11372205B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 1.8
- half_field_deg: 41.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.5 mm at f/1.8, with a half field of
41.55 degrees.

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
- Half field: 41.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.255 | air | stop in the patent, stop |
| 2 | 1.965 | 0.29 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.335 | 0.074 | air | 2 in the patent, asphere |
| 4 | 1.646 | 0.22 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.532 | 0.091 | air | 4 in the patent, asphere |
| 6 | 2.575 | 0.621 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -845.951 | 0.35 | air | 6 in the patent, asphere |
| 8 | 18.61 | 0.25 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 4.601 | 0.22 | air | 8 in the patent, asphere |
| 10 | -11.658 | 1.075 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.029 | 0.32 | air | 10 in the patent, asphere |
| 12 | -25 | 0.468 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.112 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.266 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.3684 | -2.1315E-02 | 9.8338E-03 | -2.8617E-02 | 1.5718E-02 | 0 | 0 | 0 |
| 3 | -7.2894 | -6.5421E-02 | 1.1914E-01 | -1.019E-01 | 6.1374E-02 | 0 | 0 | 0 |
| 4 | 0.47638 | -2.5197E-01 | 1.1061E-01 | -1.555E-01 | 2.4446E-01 | -1.7976E-01 | 4.5453E-02 | 0 |
| 5 | -1.2258 | -8.4582E-02 | -8.0686E-02 | 1.441E-01 | -7.538E-02 | 0 | 0 | 0 |
| 6 | -2.8834 | 1.9205E-02 | -1.071E-02 | -6.3909E-02 | 7.3739E-02 | -4.1736E-02 | 0 | 0 |
| 7 | 60 | -6.1106E-02 | -4.8359E-03 | -1.459E-02 | -2.9264E-02 | 3.5799E-02 | -1.3554E-02 | 0 |
| 8 | -10 | -3.1478E-01 | 2.586E-01 | -5.2874E-01 | 5.7294E-01 | -2.5203E-01 | 3.1835E-02 | 0 |
| 9 | -10.072 | -2.6988E-01 | 3.4883E-01 | -5.475E-01 | 5.2304E-01 | -2.3507E-01 | 3.9481E-02 | 0 |
| 10 | -10 | -7.6009E-02 | 1.2761E-01 | -1.8828E-01 | 1.1898E-01 | -2.7823E-02 | 0 | 0 |
| 11 | -4.1995 | -1.618E-01 | 1.6498E-01 | -1.5163E-01 | 9.8104E-02 | -4.1634E-02 | 1.0439E-02 | -1.1108E-03 |
| 12 | -10 | -7.4702E-02 | 1.3553E-02 | 7.2372E-04 | -2.4748E-04 | 1.505E-06 | 1.0722E-06 | 0 |
| 13 | -5.3118 | -5.6033E-02 | 2.079E-02 | -6.1078E-03 | 1.2516E-03 | -1.6926E-04 | 1.3084E-05 | -4.2606E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.55 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
