# Miniature camera lens, 5 elements, 3.995 mm, f/2.45

- lens: US11885932B2/embodiment-2
- source: US11885932B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.995
- f_number: 2.45
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.995 mm at f/2.45, with a half field
of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.172 | air | stop in the patent, stop |
| 2 | 1.563 | 1.197 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 7.578 | 0.14 | air | 2 in the patent, asphere |
| 4 | -8.139 | 0.2 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 45.274 | 0.243 | air | 4 in the patent, asphere |
| 6 | 8.474 | 0.732 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 5.374 | 0.188 | air | 6 in the patent, asphere |
| 8 | 7.683 | 0.595 | 1.6359 / 23.82 | 7 in the patent, element 4, asphere |
| 9 | -5.865 | 0.222 | air | 8 in the patent, asphere |
| 10 | 3.599 | 0.374 | 1.6153 / 25.94 | 9 in the patent, element 5, asphere |
| 11 | 1.398 | 0.283 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.444 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.8351 | -6.709E-02 | -3.2457E-02 | -3.1931E-01 | 2.05E+00 | -8.7444E+00 | 2.17E+01 | -3.217E+01 |
| 3 | 67.094 | -9.0149E-02 | -7.934E-02 | -3.2683E-01 | 2.97E+00 | -1.5716E+01 | 4.9698E+01 | -9.1674E+01 |
| 4 | 3.1277 | -1.1866E-02 | -6.6326E-01 | 6.3662E+00 | -3.648E+01 | 1.3189E+02 | -3.0025E+02 | 4.169E+02 |
| 5 | -99 | 4.2693E-02 | -2.9716E-01 | 2.9676E+00 | -1.2863E+01 | 3.5567E+01 | -6.2341E+01 | 6.6813E+01 |
| 6 | -79.351 | -3.9845E-02 | -2.449E-02 | 1.4617E-01 | -2.3694E-01 | 7.8598E-02 | 2.265E-01 | -3.4231E-01 |
| 7 | 6.2889 | -2.317E-02 | -1.5759E-01 | 3.2637E-01 | -3.6152E-01 | 2.5674E-01 | -1.1915E-01 | 3.4754E-02 |
| 8 | -55.841 | 8.1735E-02 | -2.4827E-01 | 2.484E-01 | -1.323E-01 | 2.6089E-02 | 9.1862E-03 | -6.3513E-03 |
| 9 | -19.977 | 1.181E-01 | -2.592E-01 | 2.4141E-01 | -1.4634E-01 | 6.4123E-02 | -2.0535E-02 | 4.5106E-03 |
| 10 | -34.413 | -1.4809E-01 | -1.2692E-01 | 1.8625E-01 | -9.9375E-02 | 3.1517E-02 | -6.5576E-03 | 8.906E-04 |
| 11 | -4.1104 | -2.0525E-01 | 1.0954E-01 | -4.3251E-02 | 1.3609E-02 | -3.3576E-03 | 6.034E-04 | -7.171E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.6185E+01 | -9.1826E+00 |
| 3 | 9.1162E+01 | -3.7835E+01 |
| 4 | -3.2178E+02 | 1.0549E+02 |
| 5 | -3.9764E+01 | 1.0004E+01 |
| 6 | 1.9531E-01 | -4.0294E-02 |
| 7 | -5.7657E-03 | 4.145E-04 |
| 8 | 1.3342E-03 | -9.9961E-05 |
| 9 | -5.8988E-04 | 3.3722E-05 |
| 10 | -7.206E-05 | 2.6301E-06 |
| 11 | 4.9774E-06 | -1.5277E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.995 | mm | 0.016 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.7 deg | 3.182 | mm | 0.0636 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 3.2503): the printed height may be that of the image sensor,
  or a rounded field angle.
