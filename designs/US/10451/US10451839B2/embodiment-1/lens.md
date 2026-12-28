# Miniature camera lens, 6 elements, 4.137 mm, f/2.2

- lens: US10451839B2/embodiment-1
- source: US10451839B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.137
- f_number: 2.2
- half_field_deg: 42.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.137 mm at f/2.2, with a half field of
42.94 degrees.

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
- Half field: 42.935 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.836 | 0.652 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 6.274 | 0.055 | air | 2 in the patent, asphere |
| 4 | 6.574 | 0.208 | 1.7174 / 29.52 | 3 in the patent, element 2, asphere |
| 5 | 3.502 | 0.319 | air | 4 in the patent, asphere |
| 6 | -35.4 | 0.431 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -3.936 | 0.348 | air | 6 in the patent, asphere |
| 8 | -5.813 | 0.159 | 1.7174 / 29.52 | 7 in the patent, element 4, asphere |
| 9 | -7.424 | 0.36 | air | 8 in the patent, asphere |
| 10 | 3.083 | 0.426 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -52.834 | 0.803 | air | 10 in the patent, asphere |
| 12 | -1.31 | 0.216 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -8.389 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.309 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20295 | 1.0844E-02 | -3.5075E-03 | -5.1225E-03 | 1.2164E-02 | -6.3072E-03 | 2.5049E-03 | -8.2974E-03 |
| 3 | 17.721 | -1.3694E-01 | 1.0926E-01 | -2.8209E-02 | -3.1582E-02 | 9.08E-03 | 4.5109E-03 | -8.2069E-03 |
| 4 | 21.094 | -1.6076E-01 | 1.6551E-01 | -6.1518E-02 | -2.3028E-02 | 1.107E-02 | 1.1556E-02 | -6.8498E-03 |
| 5 | 5.5956 | -4.8527E-02 | 8.4054E-02 | -2.5877E-02 | 1.2354E-02 | -4.007E-02 | 4.0539E-02 | -1.1513E-02 |
| 6 | 0 | -6.0776E-02 | 1.1709E-03 | 2.0636E-03 | -9.2178E-03 | 2.5554E-02 | -2.9301E-02 | 1.3016E-02 |
| 7 | 1.5704 | -7.1723E-02 | -1.245E-02 | 4.7644E-03 | 2.2549E-03 | -1.4154E-02 | 9.2496E-03 | -1.2809E-03 |
| 8 | -35.929 | -1.2459E-01 | 7.0319E-02 | -1.4147E-02 | -1.3676E-04 | 2.5187E-03 | -1.2678E-03 | 1.6531E-04 |
| 9 | -4.3418 | -1.2165E-01 | 6.0971E-02 | -7.8371E-04 | -2.0931E-03 | -3.263E-04 | 1.0995E-04 | -2.0394E-06 |
| 10 | -1.0747 | -6.0352E-02 | -4.7967E-04 | -5.9672E-04 | -9.5928E-04 | 5.8599E-04 | -1.8814E-04 | 2.5136E-05 |
| 11 | -6885.7 | 3.1894E-02 | -3.2007E-02 | 8.9949E-03 | -1.5491E-03 | 1.7854E-04 | -1.5769E-05 | 8.8594E-07 |
| 12 | -1.7105 | 2.2115E-02 | -1.5698E-02 | 5.8181E-03 | -9.8991E-04 | 8.9761E-05 | -4.2075E-06 | 8.7549E-08 |
| 13 | -204.4 | 4.649E-03 | -8.405E-03 | 2.6425E-03 | -5.1204E-04 | 5.2733E-05 | -2.6553E-06 | 5.9313E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.137 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.935 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
