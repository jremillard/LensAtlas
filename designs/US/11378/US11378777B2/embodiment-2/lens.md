# Miniature camera lens, 6 elements, 3.781 mm, f/2.1

- lens: US11378777B2/embodiment-2
- source: US11378777B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.781
- f_number: 2.1
- half_field_deg: 40.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.781 mm at f/2.1, with a half field of
40.16 degrees.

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
- Half field: 40.165 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 4.72 | 0.277 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.9 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.826 | 0.21 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 1.718 | 0.144 | air | 4 in the patent, asphere |
| 6 | 2.525 | 0.25 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.851 | 0.13 | air | 6 in the patent, asphere |
| 8 | 3.392 | 0.509 | 1.5439 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | -5.853 | 1.063 | air | 8 in the patent, asphere |
| 10 | -11.366 | 0.57 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.121 | 0.281 | air | 10 in the patent, asphere |
| 12 | -12.817 | 0.418 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.164 | 1.087 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.8176E-02 | 1.1336E-01 | -2.1616E-01 | -6.3219E-01 | 2.8096E+00 | -3.4664E+00 | 1.4561E+00 |
| 3 | 0 | 2.371E-02 | -6.1064E-02 | -2.3523E-01 | 1.7296E+00 | -3.4396E+00 | 3.0863E+00 | -1.0747E+00 |
| 4 | -0.15732 | -1.409E-01 | -1.0574E-01 | 1.2132E-01 | -6.3311E-02 | -1.0786E-01 | 1.632E-01 | -1.3112E-01 |
| 5 | -0.025615 | -1.2466E-01 | -2.918E-02 | -3.2167E-02 | 1.6853E-02 | -7.5597E-03 | -1.6826E-02 | 3.6418E-03 |
| 6 | -19.735 | -2.6807E-02 | 2.148E-04 | 1.6336E-02 | 1.7036E-03 | -4.5636E-03 | -2.6381E-03 | -2.6841E-03 |
| 7 | -6.5791 | -7.0638E-02 | 1.8973E-02 | 4.394E-03 | 1.4338E-03 | 4.6855E-04 | -9.012E-04 | -2.3333E-03 |
| 8 | 0 | -2.4424E-02 | -5.7717E-03 | -1.8462E-03 | 5.3489E-03 | 3.5746E-03 | -1.1063E-03 | -4.8688E-04 |
| 9 | 0 | -1.2223E-02 | -3.0719E-03 | -4.9014E-03 | 4.6555E-03 | 5.2458E-04 | 1.2382E-03 | 2.3139E-04 |
| 10 | 0 | -3.2948E-02 | 7.9344E-03 | 1.7732E-03 | -9.3432E-04 | -5.0017E-04 | -1.2982E-05 | 5.7721E-05 |
| 11 | -4.1725 | -4.0596E-02 | 2.0591E-02 | 1.262E-03 | -5.7357E-04 | -1.754E-04 | -1.2702E-05 | 1.321E-05 |
| 12 | 0 | -9.487E-03 | -1.5414E-03 | 1.1897E-03 | -2.3764E-05 | -1.7204E-05 | -1.9893E-06 | 3.801E-07 |
| 13 | -6.2216 | -2.4251E-02 | 3.7056E-03 | -3.3869E-04 | 1.0122E-06 | 2.376E-06 | -4.7271E-08 | -1.0718E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.781 | mm | 0.0151 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.165 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
