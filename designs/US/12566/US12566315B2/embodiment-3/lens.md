# Telephoto lens, 4 elements, 11.795 mm, f/3.47

- lens: US12566315B2/embodiment-3
- source: US12566315B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.795
- f_number: 3.47
- half_field_deg: 9.75
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 11.795 mm at f/3.47, with a half field of 9.75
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
- Half field: 9.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.352 | air | stop in the patent, stop |
| 2 | 3.492 | 1.427 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -4.212 | 0.08 | air | 2 in the patent, asphere |
| 4 | -2.793 | 0.954 | 1.6153 / 25.94 | 3 in the patent, element 2, asphere |
| 5 | -5.623 | 1.033 | air | 4 in the patent, asphere |
| 6 | -4.657 | 1.024 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 11.663 | 0.428 | air | 6 in the patent, asphere |
| 8 | 4.07 | 0.666 | 1.661 / 20.53 | 7 in the patent, element 4, asphere |
| 9 | 4.243 | 4.072 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 1.146 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.75917 | -7.5753E-03 | -6.0945E-05 | -1.0969E-03 | 1.1103E-03 | -8.4549E-04 | 3.9339E-04 | -1.1216E-04 |
| 3 | -7.2548 | 1.0541E-02 | -1.8698E-02 | 1.4074E-02 | 3.2794E-04 | -1.0386E-02 | 8.4848E-03 | -3.2511E-03 |
| 4 | -13.916 | -1.0845E-02 | 1.4942E-02 | -1.7887E-02 | 2.3406E-02 | -2.3425E-02 | 1.4152E-02 | -4.9853E-03 |
| 5 | -37.923 | 2.9091E-02 | -1.7466E-02 | 1.3769E-02 | -1.4575E-02 | 1.0564E-02 | -4.7612E-03 | 1.2302E-03 |
| 6 | -40.747 | 6.6033E-02 | -5.5586E-02 | 2.6761E-02 | 4.1966E-02 | -1.3177E-01 | 1.7239E-01 | -1.2918E-01 |
| 7 | 76.585 | 1.1906E-01 | -2.3661E-01 | 5.3021E-01 | -8.7497E-01 | 1.006E+00 | -7.961E-01 | 4.0685E-01 |
| 8 | -1.0609 | -7.2067E-03 | -1.7175E-01 | 4.4007E-01 | -7.6723E-01 | 9.3194E-01 | -7.7061E-01 | 4.0578E-01 |
| 9 | -63.681 | 5.5075E-02 | -2.0269E-01 | 3.7535E-01 | -5.3061E-01 | 5.4285E-01 | -3.8355E-01 | 1.7535E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.7197E-05 | -1.0737E-06 |
| 3 | 6.3424E-04 | -5.0783E-05 |
| 4 | 9.5601E-04 | -7.7318E-05 |
| 5 | -1.4991E-04 | 4.4311E-06 |
| 6 | 5.2895E-02 | -9.0858E-03 |
| 7 | -1.1693E-01 | 1.3595E-02 |
| 8 | -1.2022E-01 | 1.4945E-02 |
| 9 | -4.6181E-02 | 5.2714E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.795 | mm | 0.0472 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.75 deg | 2.04 | mm | 0.0408 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
