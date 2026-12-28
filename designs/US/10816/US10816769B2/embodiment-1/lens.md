# Miniature camera lens, 6 elements, 3.384 mm, f/2.2

- lens: US10816769B2/embodiment-1
- source: US10816769B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.384
- f_number: 2.2
- half_field_deg: 41.03
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.384 mm at f/2.2, with a half field of
41.03 degrees.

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
- Half field: 41.035 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.898 | 0.216 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.295 | 0.086 | air | 2 in the patent, asphere |
| 4 | 1.933 | 0.272 | 1.702 / 41.239 | 3 in the patent, element 2, asphere |
| 5 | 4.169 | 0.12 | air | 4 in the patent, asphere |
| 6 | 2.219 | 0.416 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | 10.511 | 0.4 | air | 6 in the patent, asphere |
| 8 | -6.959 | 0.374 | 1.535 / 56.115 | 7 in the patent, element 4, asphere |
| 9 | -2.192 | 0.466 | air | 8 in the patent, asphere |
| 10 | -0.671 | 0.231 | 1.671 / 19.243 | 9 in the patent, element 5, asphere |
| 11 | -0.953 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.501 | 0.964 | 1.535 / 56.115 | 11 in the patent, element 6, asphere |
| 13 | 1.427 | 0.816 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.9352 | -1.4306E-01 | 1.7503E-01 | -1.534E-01 | -3.8392E-02 | 1.5877E-01 | 2.0301E-01 | -3.1816E-01 |
| 3 | -3.2996 | -1.5768E-01 | 2.3853E-01 | -1.1819E-01 | -3.1045E-01 | 2.517E-01 | 7.6152E-01 | -8.0801E-01 |
| 4 | 1.8751 | -2.153E-01 | 2.0472E-01 | -1.1973E-01 | -1.0209E-01 | 4.641E-03 | 2.5139E-02 | 1.0791E-01 |
| 5 | -127.55 | 5.1133E-02 | -3.562E-02 | 1.5495E-01 | 1.4136E-01 | -3.9342E-01 | -5.8198E-01 | 9.0468E-01 |
| 6 | 0.88299 | -1.4144E-01 | 2.3956E-01 | -1.763E-01 | -6.2123E-02 | 9.1346E-03 | 1.1316E-01 | -1.562E-01 |
| 7 | -36.915 | -1.0018E-01 | -2.5983E-02 | -1.527E-02 | -1.9706E-02 | -1.1068E-02 | -4.5655E-02 | 2.8152E-03 |
| 8 | 8.1079 | -1.4976E-01 | -4.9791E-02 | -3.5295E-03 | -2.2545E-02 | 7.6111E-02 | 8.1199E-02 | -5.5383E-02 |
| 9 | 2.7158 | -8.3486E-02 | 1.5305E-02 | 4.2439E-03 | 5.0297E-03 | 3.5553E-02 | 2.979E-02 | -1.0186E-02 |
| 10 | -3.3643 | -6.5758E-02 | -1.3924E-02 | -5.2909E-03 | 1.0126E-02 | 1.9774E-03 | -6.2867E-03 | -2.0972E-03 |
| 11 | -3.1658 | -6.1013E-03 | -1.4251E-02 | 5.0829E-03 | 2.1498E-03 | 9.7278E-04 | 7.1294E-04 | 1.37E-05 |
| 12 | -12.273 | -1.1795E-01 | 1.5282E-02 | 1.1832E-03 | 1.3086E-04 | 1.4918E-06 | -1.5069E-05 | 5.2772E-07 |
| 13 | -4.9078 | -5.5464E-02 | 1.2874E-02 | -2.147E-03 | 1.3825E-04 | 1.8593E-06 | -6.0267E-07 | -2.0906E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.384 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.035 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
