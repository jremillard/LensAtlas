# Wide-angle lens, 6 elements, 3.226 mm, f/2.05

- lens: US11402610B2/embodiment-3
- source: US11402610B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.226
- f_number: 2.05
- half_field_deg: 45.32
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.226 mm at f/2.05, with a half field of
45.32 degrees.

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
- Half field: 45.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop in the patent, stop |
| 2 | 5.304 | 0.269 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 7.554 | 0.029 | air | 2 in the patent, asphere |
| 4 | 2.116 | 0.562 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -8.472 | 0.156 | air | 4 in the patent, asphere |
| 6 | -45.076 | 0.212 | 1.6447 / 22.48 | 5 in the patent, element 3, asphere |
| 7 | 4.53 | 0.315 | air | 6 in the patent, asphere |
| 8 | -3.1 | 0.374 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.95 | 0.122 | air | 8 in the patent, asphere |
| 10 | -0.809 | 0.288 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.134 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.028 | 0.867 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.044 | 1.068 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 10.635 | -1.6068E-01 | -1.2383E-01 | 4.8406E-02 | 6.8786E-01 | -1.5797E+00 | 1.0672E+00 | -2.6779E-02 |
| 3 | -127.9 | -3.0005E-01 | 2.3092E-01 | -2.2305E-01 | 1.0434E-02 | 6.4914E-01 | -1.1568E+00 | 6.8083E-01 |
| 4 | -8.0837 | -5.1548E-03 | 1.454E-01 | -8.8791E-02 | -9.0034E-02 | 6.9669E-03 | 6.563E-02 | 9.1391E-03 |
| 5 | -86.024 | -7.2426E-03 | -1.0176E-01 | -1.8985E-01 | 1.8739E-01 | 1.3147E-03 | -9.5279E-03 | 2.9576E-02 |
| 6 | 120.28 | -1.4258E-01 | -1.53E-01 | -9.3256E-02 | 2.1331E-01 | 2.0629E-01 | -1.918E-02 | -1.3227E-01 |
| 7 | 2.5997 | -5.3085E-02 | -7.6753E-02 | 2.1125E-02 | 8.5844E-02 | 1.8365E-02 | -4.8361E-02 | 2.3026E-02 |
| 8 | -4.5785 | -1.1229E-01 | 3.5417E-02 | 1.0996E-02 | -4.4542E-02 | -2.4508E-02 | 7.7644E-02 | -2.3077E-03 |
| 9 | 1.4986 | -1.0775E-01 | 5.7844E-02 | 2.4932E-02 | 8.6233E-03 | 1.2446E-02 | 5.756E-03 | -2.9464E-03 |
| 10 | -6.183 | -2.0907E-03 | 3.461E-03 | 1.0259E-02 | -1.7283E-03 | -5.9926E-03 | -2.2099E-03 | 1.2957E-03 |
| 11 | -3.5397 | 4.7171E-02 | -1.5575E-02 | -1.6149E-03 | 2.4381E-04 | 1.3798E-04 | 1.7301E-05 | -1.285E-05 |
| 12 | -7.0083 | -7.1709E-02 | 1.1068E-02 | 1.3348E-04 | -4.4804E-05 | -6.4795E-06 | -2.1621E-06 | 3.5256E-07 |
| 13 | -4.3488 | -3.9481E-02 | 7.1621E-03 | -9.3263E-04 | 5.4282E-05 | -6.8201E-07 | -1.1964E-07 | 8.4005E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.226 | mm | 0.0129 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.32 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
