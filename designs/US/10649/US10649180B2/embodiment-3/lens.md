# Miniature camera lens, 6 elements, 3.787 mm, f/2.2

- lens: US10649180B2/embodiment-3
- source: US10649180B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.787
- f_number: 2.2
- half_field_deg: 38.33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.787 mm at f/2.2, with a half field of
38.33 degrees.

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
- Half field: 38.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.784 | 0.235 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.433 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.035 | 0.285 | 1.5935 / 67 | 3 in the patent, element 2, asphere |
| 5 | 2.138 | 0.269 | air | 4 in the patent, asphere |
| 6 | 2.947 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.818 | 0.137 | air | 6 in the patent, asphere |
| 8 | 6.373 | 0.689 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.419 | 1 | air | 8 in the patent, asphere |
| 10 | -2.765 | 0.4 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -3.063 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.717 | 0.7 | 1.6355 / 23.97 | 11 in the patent, element 6, asphere |
| 13 | 1.117 | 0.406 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.6305 | -2.531E-02 | 2.5988E-02 | 3.7089E-02 | 1.5883E-03 | -1.6008E-01 | 3.0139E-01 | -1.4806E-01 |
| 3 | -6.6617 | -3.2501E-01 | 2.9065E-01 | 2.6312E-01 | -5.3069E-01 | 1.6303E-02 | 5.8766E-01 | -3.1946E-01 |
| 4 | -0.046737 | -4.5488E-01 | 2.3914E-01 | -2.5034E-01 | -1.0474E-01 | 1.3496E-01 | 1.6042E-01 | -2.1884E-01 |
| 5 | 2.013 | 1.3221E-01 | -3.6566E-01 | 1.0954E-01 | 4.6578E-02 | -2.2187E-03 | -6.8434E-02 | 1.6862E-02 |
| 6 | -1.6362 | -2.55E-01 | 1.416E-01 | 1.5083E-02 | -1.3217E-02 | -1.4276E-02 | 4.4305E-03 | 2.5183E-03 |
| 7 | -0.75642 | -3.1188E-01 | 2.0083E-01 | -4.4751E-02 | 8.1093E-03 | -3.4868E-03 | 8.9721E-04 | 1.0385E-03 |
| 8 | -38.597 | -3.1501E-02 | -2.508E-02 | 4.845E-02 | -4.5806E-03 | -6.1384E-03 | 4.8553E-05 | 9.6269E-04 |
| 9 | -0.28078 | -1.8918E-02 | 4.8864E-05 | 8.9611E-03 | -1.9893E-03 | -1.7224E-03 | 1.3886E-03 | 3.1265E-04 |
| 10 | -77.751 | -2.5099E-02 | -2.3175E-03 | -1.8848E-04 | 9.2973E-04 | -3.2933E-05 | -2.2428E-04 | 5.8866E-05 |
| 11 | 0.90262 | 1.1125E-02 | -1.0179E-02 | 4.6817E-03 | -2.9136E-04 | 6.9282E-06 | 3.996E-05 | -7.7486E-06 |
| 12 | -20.016 | -1.3749E-01 | 2.4528E-02 | -2.0556E-03 | 1.527E-04 | 7.2524E-05 | -2.8569E-06 | 0 |
| 13 | -5.6051 | -5.5601E-02 | 1.2834E-02 | -2.0863E-03 | 1.432E-04 | 1.1271E-06 | -4.7309E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.787 | mm | 0.0151 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.33 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
