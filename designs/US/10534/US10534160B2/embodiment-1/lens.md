# Miniature camera lens, 6 elements, 4.188 mm, f/2.2

- lens: US10534160B2/embodiment-1
- source: US10534160B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.188
- f_number: 2.2
- half_field_deg: 42.66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.188 mm at f/2.2, with a half field of
42.66 degrees.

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
- Half field: 42.66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.832 | 0.667 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 6.333 | 0.048 | air | 2 in the patent, asphere |
| 4 | 6.581 | 0.225 | 1.7174 / 29.52 | 3 in the patent, element 2, asphere |
| 5 | 3.511 | 0.321 | air | 4 in the patent, asphere |
| 6 | -46.995 | 0.46 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -4.238 | 0.341 | air | 6 in the patent, asphere |
| 8 | -4.834 | 0.172 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -8.673 | 0.336 | air | 8 in the patent, asphere |
| 10 | 3.161 | 0.426 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | 1480.322 | 0.803 | air | 10 in the patent, asphere |
| 12 | -1.321 | 0.256 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -10.391 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.332 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.22588 | 1.0064E-02 | -4.3103E-03 | -4.8664E-03 | 1.3054E-02 | -5.666E-03 | 2.9761E-03 | -7.3364E-03 |
| 3 | 15.006 | -1.4094E-01 | 1.0661E-01 | -2.8224E-02 | -2.984E-02 | 1.1126E-02 | 5.4723E-03 | -9.435E-03 |
| 4 | 19.599 | -1.6169E-01 | 1.6416E-01 | -6.2896E-02 | -2.4597E-02 | 9.6898E-03 | 1.0854E-02 | -6.3335E-03 |
| 5 | 5.6386 | -4.7359E-02 | 8.4573E-02 | -2.7088E-02 | 1.1095E-02 | -4.0731E-02 | 4.0421E-02 | -1.1211E-02 |
| 6 | 0 | -6.1935E-02 | 2.281E-03 | 2.9296E-03 | -9.2869E-03 | 2.5149E-02 | -2.878E-02 | 1.4598E-02 |
| 7 | 1.887 | -7.1631E-02 | -1.4454E-02 | 4.6326E-03 | 2.8593E-03 | -1.358E-02 | 9.512E-03 | -1.3512E-03 |
| 8 | -47.231 | -1.2406E-01 | 7.0329E-02 | -1.4122E-02 | -1.259E-04 | 2.5121E-03 | -1.2812E-03 | 1.5315E-04 |
| 9 | -3.4055 | -1.2185E-01 | 6.1037E-02 | -7.6615E-04 | -2.0872E-03 | -3.2261E-04 | 1.1216E-04 | -9.2064E-07 |
| 10 | -0.60837 | -5.7458E-02 | -6.6153E-04 | -5.7505E-04 | -9.4704E-04 | 5.8938E-04 | -1.8748E-04 | 2.5274E-05 |
| 11 | 452520 | 3.022E-02 | -3.1945E-02 | 8.985E-03 | -1.5507E-03 | 1.7839E-04 | -1.5787E-05 | 8.8404E-07 |
| 12 | -1.7146 | 2.218E-02 | -1.5691E-02 | 5.8198E-03 | -9.8984E-04 | 8.972E-05 | -4.2065E-06 | 8.604E-08 |
| 13 | -251.02 | 4.71E-03 | -8.4114E-03 | 2.6417E-03 | -5.1216E-04 | 5.2717E-05 | -2.6574E-06 | 5.9068E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.188 | mm | 0.0168 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.66 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
