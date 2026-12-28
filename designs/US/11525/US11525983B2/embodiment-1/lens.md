# Miniature camera lens, 5 elements, 6.25 mm, f/2.48

- lens: US11525983B2/embodiment-1
- source: US11525983B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.25
- f_number: 2.48
- half_field_deg: 22.64
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including five lenses of +−−+− refractive powers". It has 5 elements and 10 aspheric surfaces. The
focal length is 6.25 mm at f/2.48, with a half field of 22.64 degrees.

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
- Half field: 22.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.496 | air | stop in the patent, stop |
| 2 | 1.723 | 0.928 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -22.226 | 0.118 | air | 2 in the patent, asphere |
| 4 | 3.018 | 0.277 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 1.487 | 0.449 | air | 4 in the patent, asphere |
| 6 | 87.862 | 0.298 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 24.552 | 1.523 | air | 6 in the patent, asphere |
| 8 | -3.686 | 0.582 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | -3.015 | 0.099 | air | 8 in the patent, asphere |
| 10 | -4.154 | 0.326 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 42.264 | 0.534 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.372 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1798 | 6.02E-03 | -1.006E-02 | 3.743E-02 | -7.309E-02 | 8.589E-02 | -5.967E-02 | 2.359E-02 |
| 3 | 58.121 | 5.61E-03 | 1.2272E-01 | -2.9976E-01 | 4.4509E-01 | -4.127E-01 | 2.2439E-01 | -5.968E-02 |
| 4 | -22.515 | -3.962E-02 | 2.5731E-01 | -6.8081E-01 | 1.5244E+00 | -2.47E+00 | 2.7216E+00 | -1.9565E+00 |
| 5 | 0.98615 | -2.2869E-01 | 5.1457E-01 | -2.1082E+00 | 8.6195E+00 | -2.3736E+01 | 4.1976E+01 | -4.5857E+01 |
| 6 | 99.9 | 7.381E-02 | 6.048E-02 | 3.613E-01 | -1.0315E+00 | 1.8156E+00 | -1.9902E+00 | 1.2529E+00 |
| 7 | 99 | 1.0248E-01 | 1.6812E-01 | -4.7008E-01 | 1.9855E+00 | -5.1858E+00 | 8.4931E+00 | -8.3836E+00 |
| 8 | -4.0713 | -7.901E-02 | 2.0185E-01 | -5.2189E-01 | 7.2512E-01 | -6.2311E-01 | 3.4067E-01 | -1.1642E-01 |
| 9 | 1.6932 | -2.1715E-01 | 5.2027E-01 | -7.775E-01 | 6.9742E-01 | -3.9637E-01 | 1.4715E-01 | -3.54E-02 |
| 10 | 0.46095 | -3.9425E-01 | 6.6379E-01 | -7.4271E-01 | 5.4055E-01 | -2.507E-01 | 7.287E-02 | -1.275E-02 |
| 11 | -99 | -1.7349E-01 | 1.4049E-01 | -7.184E-02 | 2.226E-02 | -4.46E-03 | 6.2E-04 | -7E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -4.6E-03 | 2.8E-04 |
| 3 | 1.5E-03 | 1.85E-03 |
| 4 | 8.2073E-01 | -1.5071E-01 |
| 5 | 2.7984E+01 | -7.3027E+00 |
| 6 | -4.1476E-01 | 5.76E-02 |
| 7 | 4.5519E+00 | -1.0462E+00 |
| 8 | 2.277E-02 | -1.93E-03 |
| 9 | 5.08E-03 | -3.3E-04 |
| 10 | 1.22E-03 | -5E-05 |
| 11 | 1E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.25 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.64 deg | 2.619 | mm | 0.0524 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
