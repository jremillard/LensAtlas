# Telephoto lens, 4 elements, 11.701 mm, f/3.44

- lens: US12566315B2/embodiment-4
- source: US12566315B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.701
- f_number: 3.44
- half_field_deg: 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 11.701 mm at f/3.44, with a half field of 9.8
degrees.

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
- Half field: 9.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.526 | air | stop in the patent, stop |
| 2 | 2.915 | 1.7 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -29.117 | 0.109 | air | 2 in the patent, asphere |
| 4 | -64.466 | 0.43 | 1.64 / 23.54 | 3 in the patent, element 2, asphere |
| 5 | 3.785 | 1.882 | air | 4 in the patent, asphere |
| 6 | 10.702 | 0.42 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 5.739 | 0.05 | air | 6 in the patent, asphere |
| 8 | 3.407 | 1.159 | 1.661 / 20.53 | 7 in the patent, element 4, asphere |
| 9 | 4.148 | 4.011 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 1.08 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.86629 | -4.0252E-03 | -4.021E-03 | 6.3019E-03 | -5.5064E-03 | 2.4055E-03 | -4.7397E-04 | -1.2078E-05 |
| 3 | -200 | 4.2276E-02 | -1.5231E-01 | 3.7212E-01 | -4.9249E-01 | 3.8358E-01 | -1.8195E-01 | 5.1703E-02 |
| 4 | 200.04 | 2.9384E-02 | -1.4687E-01 | 3.7569E-01 | -5.1904E-01 | 4.2335E-01 | -2.1039E-01 | 6.2649E-02 |
| 5 | -14.578 | 2.6954E-02 | -5.3088E-02 | 1.354E-01 | -2.2759E-01 | 2.3823E-01 | -1.5378E-01 | 5.9591E-02 |
| 6 | -186.75 | 6.6438E-02 | -1.4436E-01 | 3.8228E-01 | -7.8694E-01 | 1.1164E+00 | -1.0299E+00 | 5.8347E-01 |
| 7 | 15.74 | 7.9002E-02 | -5.1426E-01 | 1.7254E+00 | -3.5999E+00 | 4.973E+00 | -4.4668E+00 | 2.4729E+00 |
| 8 | 0.65999 | 1.3859E-02 | -3.6572E-01 | 1.3305E+00 | -2.8453E+00 | 3.9437E+00 | -3.5115E+00 | 1.9169E+00 |
| 9 | -56.971 | 7.6119E-02 | -1.6564E-01 | 3.2367E-01 | -5.1591E-01 | 5.8613E-01 | -4.4451E-01 | 2.1166E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.0115E-05 | -2.3523E-06 |
| 3 | -8.0655E-03 | 5.2605E-04 |
| 4 | -1.0247E-02 | 7.014E-04 |
| 5 | -1.2643E-02 | 1.1136E-03 |
| 6 | -1.8369E-01 | 2.4571E-02 |
| 7 | -7.6115E-01 | 9.9194E-02 |
| 8 | -5.8028E-01 | 7.4289E-02 |
| 9 | -5.6872E-02 | 6.5477E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.701 | mm | 0.0468 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.8 deg | 2.04 | mm | 0.0408 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
