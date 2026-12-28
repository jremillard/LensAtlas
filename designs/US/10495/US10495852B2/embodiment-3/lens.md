# Miniature camera lens, 6 elements, 4.257 mm, f/2.2

- lens: US10495852B2/embodiment-3
- source: US10495852B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.257
- f_number: 2.2
- half_field_deg: 42.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.257 mm at f/2.2, with a half field of
42.26 degrees.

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
- Half field: 42.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop in the patent, stop |
| 2 | 1.964 | 0.474 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.587 | 0.039 | air | 2 in the patent, asphere |
| 4 | 7.933 | 0.215 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 5.309 | 0.552 | air | 4 in the patent, asphere |
| 6 | -5.037 | 0.21 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -475.516 | 0.024 | air | 6 in the patent, asphere |
| 8 | 4.552 | 0.305 | 1.8014 / 45.45 | 7 in the patent, element 4, asphere |
| 9 | 11.012 | 0.695 | air | 8 in the patent, asphere |
| 10 | 40.95 | 0.612 | 1.741 / 52.64 | 9 in the patent, element 5, asphere |
| 11 | -2.969 | 1.047 | air | 10 in the patent, asphere |
| 12 | -2.144 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.689 | 0.171 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.053687 | -6.4092E-03 | -1.3749E-02 | -1.699E-03 | -2.8865E-02 | -1.8632E-02 | 3.0831E-02 | -1.1318E-02 |
| 3 | 10.071 | -8.8529E-02 | 3.2058E-03 | 6.1402E-03 | -5.4875E-03 | -3.8065E-03 | -3.1571E-03 | 1.6312E-04 |
| 4 | -49.678 | -3.6114E-02 | 4.5196E-02 | 3.4871E-02 | 2.7061E-03 | -7.9802E-03 | -5.498E-03 | 2.1264E-03 |
| 5 | 0 | 1.2418E-02 | 2.9753E-02 | 1.5909E-02 | -3.6506E-03 | -5.1528E-05 | 7.0234E-04 | -2.1756E-03 |
| 6 | 10.815 | -4.2243E-02 | -4.0424E-02 | 5.2953E-03 | 1.7416E-02 | -1.2094E-02 | -1.247E-02 | 1.4124E-02 |
| 7 | 0 | -8.7205E-02 | 1.4534E-02 | 1.1419E-02 | -1.3635E-02 | 7.2559E-03 | -2.8117E-03 | 1.6348E-03 |
| 8 | -0.013471 | -9.4627E-02 | 4.4071E-02 | -4.6383E-03 | -1.0129E-03 | 4.1889E-04 | 1.5045E-04 | -9.2761E-05 |
| 9 | -9.2577 | -5.0744E-02 | 8.5464E-03 | 7.0774E-04 | 2.8959E-03 | -5.6227E-04 | 7.5398E-05 | -6.1969E-05 |
| 10 | 65.036 | -8.7078E-03 | 5.5634E-03 | -3.0222E-03 | 3.8552E-04 | 1.4E-05 | 1.7819E-06 | -8.8015E-07 |
| 11 | -0.18313 | 1.444E-02 | 5.1986E-03 | -1.8712E-03 | 2.5339E-04 | -6.8177E-06 | -8.9704E-07 | 2.6158E-08 |
| 12 | -2.6183 | -4.507E-02 | 7.5036E-03 | 1.0661E-04 | -6.3773E-05 | -5.3059E-06 | 1.3456E-06 | -5.5252E-08 |
| 13 | 3.4198 | -3.8349E-02 | 4.0567E-03 | -1.9956E-04 | 5.5546E-06 | -5.262E-06 | 7.8321E-07 | -3.6438E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.257 | mm | 0.017 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.26 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
