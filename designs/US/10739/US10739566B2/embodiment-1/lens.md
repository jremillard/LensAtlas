# Miniature camera lens, 5 elements, 3.2203443 mm, f/1.961

- lens: US10739566B2/embodiment-1
- source: US10739566B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2203443
- f_number: 1.961
- half_field_deg: 44.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.2203443 mm at f/1.961, with a half
field of 44.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.255 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.54 | 0.401 | 1.5445 / 55.99 | element 1, asphere |
| 2 | 3.386 | 0.375 | air | asphere |
| 3 | -8.225 | 0.403 | 1.8059 / 40.95 | element 2, asphere |
| 4 | -2.206 | 0.03 | air | asphere |
| 5 | -6.225 | 0.27 | 1.6713 / 19.24 | element 3, asphere |
| 6 | 6.398 | 0.569 | air | asphere |
| 7 | -2.456 | 0.746 | 1.615 / 25.92 | element 4, asphere |
| 8 | -1.104 | 0.245 | air | asphere |
| 9 | 2.12 | 0.392 | 1.6448 / 22.44 | element 5, asphere |
| 10 | 0.863 | 0.3 | air | asphere |
| 11 | infinity | 0.11 | 1.516 / 64.16 |  |
| 12 | infinity | 0.656 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.99484 | -5.0925E-02 | 1.6936E-01 | -1.2939E+00 | 5.0759E+00 | -1.3103E+01 | 2.1287E+01 | -2.1207E+01 | 1.1658E+01 | -2.6989E+00 |
| 2 | -4.9678 | 1.6007E-02 | -2.3523E-01 | 1.9422E+00 | -1.0971E+01 | 3.6293E+01 | -7.4063E+01 | 9.0347E+01 | -6.0072E+01 | 1.6723E+01 |
| 3 | 4.6353 | -6.1302E-02 | 4.9132E-02 | -1.2504E+00 | 6.7277E+00 | -2.1944E+01 | 4.2269E+01 | -4.6087E+01 | 2.418E+01 | -3.3537E+00 |
| 4 | -6.8882 | -2.7997E-01 | 7.0602E-01 | -2.3732E+00 | 4.4327E+00 | -3.2055E+00 | -5.5254E+00 | 1.5792E+01 | -1.4954E+01 | 5.2807E+00 |
| 5 | -42.717 | -4.6267E-01 | 1.2516E+00 | -4.7971E+00 | 1.4121E+01 | -3.1191E+01 | 4.7998E+01 | -4.84E+01 | 2.886E+01 | -7.7203E+00 |
| 6 | 20.507 | -2.2423E-01 | 2.3486E-01 | -3.2297E-01 | 1.5343E-01 | 2.7605E-01 | -6.1444E-01 | 5.2621E-01 | -2.0159E-01 | 2.7261E-02 |
| 7 | -2.7812 | -5.4401E-02 | -1.5043E-01 | 5.9712E-01 | -1.6503E+00 | 2.7845E+00 | -2.8372E+00 | 1.7015E+00 | -5.4742E-01 | 7.2473E-02 |
| 8 | -0.93003 | -8.4513E-03 | 2.3256E-01 | -6.4427E-01 | 9.7819E-01 | -9.319E-01 | 5.6659E-01 | -2.0825E-01 | 4.1705E-02 | -3.484E-03 |
| 9 | -42.583 | -1.9195E-01 | 1.385E-01 | -7.5809E-02 | 3.245E-02 | -9.9894E-03 | 2.0819E-03 | -2.7676E-04 | 2.1138E-05 | -7.0595E-07 |
| 10 | -5.5966 | -1.2564E-01 | 8.0795E-02 | -3.945E-02 | 1.3421E-02 | -3.1349E-03 | 4.9089E-04 | -4.9142E-05 | 2.8425E-06 | -7.2311E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22034 | mm | 0.0129 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- F-number: the focal length divided by the printed entrance pupil diameter of 1.642. The file had
  the focal length of embodiment 2.
- **Doubtful values:** `f` (calculated 3.206). The printed focal lengths of the single elements are
  also 0.5 to 1.3 % longer than the table gives, the more so the lower the Abbe number, as for red
  light. In embodiment 2 they agree.
