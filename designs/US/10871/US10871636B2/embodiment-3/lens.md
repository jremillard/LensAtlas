# Miniature camera lens, 6 elements, 3.312 mm, f/2.2

- lens: US10871636B2/embodiment-3
- source: US10871636B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.312
- f_number: 2.2
- half_field_deg: 41.51
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.312 mm at f/2.2, with a half field of
41.51 degrees.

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
- Half field: 41.51 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 2.023 | 0.215 | 1.671 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.423 | 0.101 | air | 2 in the patent, asphere |
| 4 | 2.266 | 0.24 | 1.903 / 31.01 | 3 in the patent, element 2, asphere |
| 5 | 4.206 | 0.033 | air | 4 in the patent, asphere |
| 6 | 2.816 | 0.487 | 1.545 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -20.938 | 0.465 | air | 6 in the patent, asphere |
| 8 | -7.824 | 0.347 | 1.535 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.096 | 0.351 | air | 8 in the patent, asphere |
| 10 | -0.686 | 0.295 | 1.923 / 18.9 | 9 in the patent, element 5, asphere |
| 11 | -1.025 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.474 | 1.006 | 1.535 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.553 | 0.822 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1966 | -1.4228E-01 | 1.2867E-01 | -2.1112E-01 | 2.1982E-01 | 5.9718E-02 | -2.0014E-01 | 3.9414E-02 |
| 3 | -1.7821 | -1.4911E-01 | 1.3141E-01 | -5.2365E-02 | -2.8772E-01 | 1.8598E-01 | 3.73E-01 | -6.6595E-01 |
| 4 | 4.3417 | -8.7969E-02 | 8.3778E-02 | -1.7886E-01 | -7.7747E-02 | -1.2165E-01 | -2.4391E-01 | 1.613E-01 |
| 5 | -75.968 | 1.3878E-01 | 5.5413E-02 | -2.6625E-02 | -3.2453E-01 | -2.3781E-01 | 4.921E-01 | 5.41E-02 |
| 6 | 7.0634 | -1.3818E-02 | 2.202E-01 | -4.1546E-01 | -3.4964E-02 | 2.2054E-01 | 1.1215E-01 | -2.4347E-01 |
| 7 | 0 | -8.0097E-02 | -4.2115E-02 | -4.4224E-02 | 1.0823E-02 | -1.111E-02 | 2.5705E-02 | -6.3914E-02 |
| 8 | 2.5639 | -1.3053E-01 | -4.2653E-02 | -3.9598E-02 | -2.7959E-02 | 3.9075E-02 | 2.4321E-02 | 4.9439E-03 |
| 9 | 2.3229 | -4.8227E-02 | 2.0414E-02 | -2.1248E-02 | -1.4413E-02 | 3.5179E-02 | 3.9298E-02 | -1.6195E-02 |
| 10 | -3.1114 | -9.2033E-02 | -4.2227E-03 | -2.1585E-02 | 1.0687E-02 | 1.6789E-02 | 2.7324E-04 | -7.8764E-03 |
| 11 | -3.0347 | -3.1786E-02 | -1.5771E-02 | 7.3989E-03 | 2.541E-03 | 9.7056E-04 | 8.8625E-04 | 3.8161E-05 |
| 12 | -9.281 | -1.1522E-01 | 1.7309E-02 | 8.4515E-04 | 1.1419E-04 | -1.8072E-05 | -2.5452E-05 | 3.296E-06 |
| 13 | -4.179 | -5.7827E-02 | 1.3844E-02 | -2.3312E-03 | 1.7349E-04 | 1.1926E-07 | -9.6543E-07 | 3.3004E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.312 | mm | 0.0132 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.51 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
