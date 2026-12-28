# Miniature camera lens, 6 elements, 4.42 mm, f/2.25

- lens: US9817214B2/embodiment-8
- source: US9817214B2
- example: Embodiment 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.42
- f_number: 2.25
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lenses and
photographing apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 4.42 mm at
f/2.25, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 2.227 | 0.538 | 1.544 / 56 | element 1, asphere |
| 3 | -200.454 | 0.065 | air | asphere |
| 4 | 46.421 | 0.491 | 1.544 / 56 | element 2, asphere |
| 5 | -6.219 | 0.05 | air | asphere |
| 6 | 7.623 | 0.25 | 1.642 / 22 | element 3, asphere |
| 7 | 2.349 | 0.375 | air | asphere |
| 8 | -14.924 | 0.515 | 1.64 / 23 | element 4, asphere |
| 9 | -5.309 | 0.505 | air | asphere |
| 10 | -7.089 | 0.485 | 1.642 / 22 | element 5, asphere |
| 11 | 29.279 | 0.13 | air | asphere |
| 12 | 1.681 | 0.766 | 1.535 / 56 | element 6, asphere |
| 13 | 1.504 | 0.341 | air | asphere |
| 14 | infinity | 0.11 | 1.514 / 55 |  |
| 15 | infinity | 0.709 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.254 | -2.133E-02 | 5.2094E-03 | -8.5996E-02 | 1.2636E-01 | -1.2519E-01 | 7.412E-02 | -1.8002E-02 |
| 3 | -200 | -1.0221E-01 | 4.4392E-02 | -8.1382E-02 | 2.748E-01 | -3.729E-01 | 2.4252E-01 | -6.4494E-02 |
| 4 | -640.21 | -7.9436E-02 | 9.9051E-02 | -1.4981E-01 | 4.3731E-01 | -6.1408E-01 | 4.13E-01 | -1.1269E-01 |
| 5 | -109.59 | -1.0933E-01 | 4.0076E-01 | -9.5377E-01 | 1.347E+00 | -1.2268E+00 | 6.7841E-01 | -1.7106E-01 |
| 6 | 47.468 | -1.527E-01 | 4.9832E-01 | -1.1004E+00 | 1.5526E+00 | -1.4556E+00 | 8.5739E-01 | -2.3382E-01 |
| 7 | -14.645 | 1.2399E-02 | 9.1336E-02 | -9.203E-02 | 2.4829E-02 | 5.9911E-02 | -6.1988E-02 | 2.5828E-02 |
| 8 | 80.277 | -6.2579E-02 | -3.1877E-02 | 1.4355E-01 | -2.1342E-01 | 1.5979E-01 | -4.1055E-02 | -1.0025E-02 |
| 9 | 13.313 | -3.6279E-02 | -4.8148E-02 | 1.1772E-01 | -1.2016E-01 | 8.3126E-02 | -3.1745E-02 | 4.6679E-03 |
| 10 | -171.2 | 1.0638E-02 | -1.0189E-01 | 6.1091E-02 | -2.1235E-02 | 4.8826E-03 | -6.0568E-04 | -5.1895E-05 |
| 11 | 178.99 | -1.7029E-02 | -1.6637E-02 | 2.1872E-03 | 2.334E-03 | -1.0591E-03 | 1.9164E-04 | -1.4024E-05 |
| 12 | -5.0155 | -1.3326E-01 | 6.7947E-02 | -2.8414E-02 | 7.7664E-03 | -1.2016E-03 | 9.6381E-05 | -3.1326E-06 |
| 13 | -4.2973 | -7.056E-02 | 2.7386E-02 | -8.3281E-03 | 1.6769E-03 | -2.1669E-04 | 1.5988E-05 | -4.9639E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.42 | mm | 0.0177 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, focal
  length.
