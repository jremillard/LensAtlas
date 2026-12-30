# Miniature camera lens, 6 elements, 3.67 mm, f/1.87

- lens: US11287614B2/embodiment-1
- source: US11287614B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 1.87
- half_field_deg: 40.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.67 mm at f/1.87, with a half field of
40.73 degrees.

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
- Half field: 40.735 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.031 | air | stop in the patent, stop |
| 2 | 4.636 | 0.307 | 1.5463 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -8.784 | 0.043 | air | 2 in the patent, asphere |
| 4 | 2.368 | 0.24 | 1.6782 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 1.972 | 0.421 | air | 4 in the patent, asphere |
| 6 | 35.572 | 0.536 | 1.5467 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 35.382 | 0.031 | air | 6 in the patent, asphere |
| 8 | 6.286 | 0.263 | 1.6782 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 6.045 | 0.24 | air | 8 in the patent, asphere |
| 10 | 8.409 | 0.399 | 1.5467 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.698 | 0.58 | air | 10 in the patent, asphere |
| 12 | -14.959 | 0.398 | 1.5461 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 1.508 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.728 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.73649 | -2.7188E-02 | 9.6494E-03 | -1.5468E-01 | 3.0118E-01 | -3.21E-01 | 1.8864E-01 | -5.6468E-02 |
| 3 | -207.84 | -2.0895E-01 | 4.0303E-01 | -4.9445E-01 | 3.4544E-01 | -1.5756E-01 | 3.4466E-02 | -3.0523E-03 |
| 4 | -5.4501 | -3.4146E-01 | 5.534E-01 | -4.5738E-01 | 4.558E-02 | 2.0425E-01 | -8.823E-02 | 2.1461E-03 |
| 5 | -5.2049 | -2.5309E-01 | 3.6265E-01 | -6.8887E-01 | 1.5859E+00 | -2.2631E+00 | 1.6419E+00 | -3.4496E-01 |
| 6 | 1249.2 | -4.2798E-02 | -9.2841E-02 | 2.8728E-01 | -8.7034E-01 | 1.5927E+00 | -1.4073E+00 | 4.4807E-01 |
| 7 | -125620 | -3.5564E-01 | -1.7818E-01 | 1.2027E+00 | -2.4524E+00 | 2.4535E+00 | -1.1846E+00 | 2.0942E-01 |
| 8 | -225.67 | -4.9851E-01 | 1.8153E-01 | 8.5532E-02 | 5.7356E-01 | -1.8917E+00 | 1.8897E+00 | -6.1275E-01 |
| 9 | -5.415 | -3.3705E-01 | 2.3504E-02 | 3.4193E-01 | -4.1648E-01 | 1.8246E-01 | -2.715E-02 | 1.1311E-02 |
| 10 | 43.426 | -1.636E-02 | -1.6242E-01 | -7.3101E-02 | 3.262E-01 | -3.3158E-01 | 1.3961E-01 | -2.1672E-02 |
| 11 | -6.3415 | 6.1802E-03 | -1.8745E-02 | -9.8313E-02 | 1.4921E-01 | -7.6973E-02 | 1.774E-02 | -1.7253E-03 |
| 12 | 35.815 | -2.9715E-01 | 1.319E-01 | 2.4017E-03 | -1.4802E-02 | 4.2441E-03 | -4.9825E-04 | 1.9594E-05 |
| 13 | -6.8036 | -1.7444E-01 | 1.1776E-01 | -5.011E-02 | 1.3848E-02 | -2.4011E-03 | 2.3652E-04 | -1.0026E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.735 deg | 3.226 | mm | 0.0645 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 4 of the 5 materials are known glasses
  or plastics that have this index at 555 nm, and 1 fits the d line. So the line named in the patent
  is probably wrong. It is kept here as printed.
