# Miniature camera lens, 7 elements, 5.216 mm, f/1.58

- lens: US11567301B2/embodiment-3
- source: US11567301B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.216
- f_number: 1.58
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 7 elements and 14 aspheric surfaces. The focal length is 5.216 mm at f/1.58, with a half
field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.708 | air | stop in the patent, stop |
| 2 | 2.13 | 0.997 | 1.5357 / 74.64 | 1 in the patent, element 1, asphere |
| 3 | 6.532 | 0.132 | air | 2 in the patent, asphere |
| 4 | 5.539 | 0.23 | 1.6153 / 25.94 | 3 in the patent, element 2, asphere |
| 5 | 4.263 | 0.396 | air | 4 in the patent, asphere |
| 6 | 68.231 | 0.23 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 9.306 | 0.082 | air | 6 in the patent, asphere |
| 8 | 9.154 | 0.582 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -38.26 | 0.475 | air | 8 in the patent, asphere |
| 10 | 6.914 | 0.357 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 4.647 | 0.241 | air | 10 in the patent, asphere |
| 12 | 4.302 | 0.616 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -3.232 | 0.415 | air | 12 in the patent, asphere |
| 14 | -6.429 | 0.32 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 1.842 | 0.264 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.655 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.38111 | 4.498E-03 | 1.9764E-03 | -8.236E-04 | 7.848E-04 | -4.2257E-04 | 1.4906E-04 | -2.7774E-05 |
| 3 | 2.2558 | -3.5027E-02 | 2.0526E-02 | -1.2714E-02 | 8.4478E-03 | -4.5774E-03 | 1.3794E-03 | -1.6617E-04 |
| 4 | -26.281 | -4.3483E-02 | 2.0403E-02 | 2.3798E-02 | -3.421E-02 | 2.044E-02 | -6.2097E-03 | 8.4183E-04 |
| 5 | 7.8556 | -4.8126E-02 | 1.541E-02 | 2.5219E-02 | -3.8555E-02 | 2.3224E-02 | -7.2259E-03 | 8.8428E-04 |
| 6 | 98.77 | -6.3745E-02 | 6.3073E-02 | -1.0598E-01 | 1.1035E-01 | -7.1636E-02 | 2.4554E-02 | -3.2761E-03 |
| 7 | -64.616 | -1.0959E-01 | 1.6224E-01 | -2.3267E-01 | 2.1773E-01 | -1.2319E-01 | 3.742E-02 | -4.4574E-03 |
| 8 | -31.876 | -1.054E-01 | 1.3017E-01 | -1.6672E-01 | 1.4087E-01 | -7.1687E-02 | 1.9213E-02 | -1.9936E-03 |
| 9 | 0 | -6.177E-02 | 4.5737E-02 | -5.1757E-02 | 3.425E-02 | -1.315E-02 | 2.5592E-03 | -1.9317E-04 |
| 10 | -35.255 | -1.3132E-01 | 1.1029E-01 | -8.0872E-02 | 3.3879E-02 | -8.1066E-03 | 9.5293E-04 | -3.8613E-05 |
| 11 | -11.58 | -1.7259E-01 | 9.497E-02 | -4.5862E-02 | 1.3655E-02 | -2.0804E-03 | 1.3981E-04 | -2.5305E-06 |
| 12 | -3.0199 | -1.3047E-02 | -2.5079E-02 | 1.0253E-02 | -3.2603E-03 | 6.4263E-04 | -6.2027E-05 | 2.2705E-06 |
| 13 | -18.276 | 7.6991E-02 | -6.0992E-02 | 1.9678E-02 | -4.2763E-03 | 6.313E-04 | -5.3011E-05 | 1.8275E-06 |
| 14 | 0.015022 | -1.3554E-01 | 4.5571E-02 | -6.9735E-03 | 6.0596E-04 | -3.0722E-05 | 8.5122E-07 | -1.0034E-08 |
| 15 | -10.837 | -8.4092E-02 | 2.9394E-02 | -5.8713E-03 | 7.0357E-04 | -5.198E-05 | 2.1759E-06 | -3.8803E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.216 | mm | 0.0209 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40 deg | 4.636 | mm | 0.0927 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 4.45939): the printed height may be that of the image sensor,
  or a rounded field angle.
