# Miniature camera lens, 10 elements, f/1.6

- lens: US12761449B2/example-6
- source: US12761449B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.81
- f_number: 1.6
- half_field_deg: 39.81
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 10 elements and 15 aspheric surfaces. The patent prints no focal length; the table gives 6.853 mm at f/1.6, with a
half field of 39.81 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.07 behind surface 7, the middle of the space.
- Entrance pupil diameter 4.283.
- Half field: 39.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.11 | 0.36 | 1.543 / 56 | element 1, asphere, conic |
| 3 | 3.2 | 0.07 | air | asphere, conic |
| 4 | 3.04 | 1 | 1.543 / 56 | element 2, asphere, conic |
| 5 | 44.87 | 0.05 | air | asphere |
| 6 | 14.58 | 0.25 | 1.64 / 23.5 | element 3, asphere |
| 7 | 4.52 | 0.14 | air | asphere |
| 8 | 5.26 | 0.51 | 1.497 / 81.6 | element 4, asphere |
| 9 | 10.25 | 0.37 | air | asphere |
| 10 | -11.26 | 0.31 | 1.671 / 19.4 | element 5, asphere |
| 11 | -11.15 | 0.25 | air | asphere |
| 12 | 31 | 0.25 | 1.671 / 19.4 | element 6, asphere |
| 13 | 16.17 | 0.22 | air | asphere, conic |
| 14 | 165.1 | 0.51 | 1.497 / 81.6 | element 7, asphere |
| 15 | 22.05 | 0.2 | air | asphere |
| 16 | -7.09 | 0.33 | 1.615 / 25.9 | element 8, asphere |
| 17 | -8.1 | 0.12 | air | asphere |
| 18 | 2.39 | 0.45 | 1.543 / 56 | element 9, asphere |
| 19 | 4.52 | 1.44 | air | asphere |
| 20 | 34.24 | 0.42 | 1.535 / 56 | element 10, asphere |
| 21 | 3.27 | 0.5 | air | asphere |
| 22 | infinity | 0.21 | 1.516 / 64.2 |  |
| 23 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.2 | 1.3E-02 | -5.3E-03 | 3.1E-03 | -2.3E-03 | 9.5E-04 | -2.3E-04 | 0 |
| 3 | -11 | 1.1E-02 | -2E-02 | 2.1E-02 | -1.4E-02 | 6.6E-03 | -1.9E-03 | 0 |
| 4 | -4.8 | -1.4E-03 | -5.3E-03 | 1.3E-02 | -1.2E-02 | 6.7E-03 | -2.3E-03 | 0 |
| 5 | 99 | 6.8E-03 | -3.4E-02 | 4E-02 | -2.7E-02 | 1.1E-02 | -3E-03 | 0 |
| 6 | 23.2 | 1.2E-02 | -5.5E-02 | 7.5E-02 | -5.8E-02 | 2.8E-02 | -8.5E-03 | 0 |
| 7 | 4.6 | -5.9E-03 | -1.9E-02 | 2.7E-02 | -1.9E-02 | 7.5E-03 | -1.5E-03 | 0 |
| 8 | -5.2 | 1.3E-02 | -5.3E-03 | 3.1E-03 | -2.3E-03 | 9.5E-04 | -2.3E-04 | 0 |
| 9 | -5.6 | 3.3E-04 | -1.1E-02 | 1.9E-02 | -1.7E-02 | 9.6E-03 | -3.2E-03 | 0 |
| 10 | -26 | -4.4E-03 | 1E-02 | -1.9E-02 | 2.2E-02 | -1.6E-02 | 6.9E-03 | 0 |
| 11 | 12 | 4.8E-03 | -2.5E-02 | 4.3E-02 | -4.2E-02 | 2.5E-02 | -9.2E-03 | 0 |
| 12 | 10 | 7E-03 | -3E-02 | 4E-02 | -3E-02 | 2E-02 | -4E-03 | 0 |
| 13 | 50 | -2E-02 | -2.2E-02 | 3.8E-02 | -4.2E-02 | 3E-02 | -1.4E-02 | -1E-03 |
| 14 | -64 | -2.9E-02 | -3.9E-02 | 1E-01 | -1.2E-01 | 7.9E-02 | -3.1E-02 | -1E-03 |
| 15 | 11 | -7.6E-02 | -2.2E-04 | 9.9E-02 | -1.3E-01 | 8.8E-02 | -3.3E-02 | -1E-03 |
| 16 | 3.4 | -8.5E-03 | 7.6E-02 | -9E-02 | 5.2E-02 | -1.7E-02 | 3.6E-03 | 0 |
| 17 | 2 | -1E-03 | 1E-02 | -1E-02 | 4E-03 | -1E-03 | 2E-04 | 0 |
| 18 | -7 | 6.5E-03 | -2.2E-02 | 1.4E-02 | -5E-03 | 1.1E-03 | -1.5E-04 | 0 |
| 19 | -15 | 2.5E-02 | -1.9E-02 | 7.3E-03 | -1.8E-03 | 3E-04 | -3.1E-05 | 0 |
| 20 | 35 | -5.7E-02 | 1.2E-02 | -1.3E-03 | 5.9E-05 | 1.6E-06 | -3.3E-07 | 0 |
| 21 | -7 | -4E-02 | 9E-03 | -1E-03 | 1E-04 | -9E-06 | 3E-07 | 0 |

| surface | A18 |
|---|---|
| 13 | -1E-03 |
| 14 | -1E-03 |
| 15 | -1E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.81 | mm | 0.0564 | printed | text of the example in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.32 | mm | 0.14 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: the table gives 6.853 mm and the patent prints 6.81. The reason is not known; the
  patent may print it for another wavelength. The tolerance of the expected value is wide enough for
  this.
- The patent prints A16 and higher with three decimals only (0.000 or 0.001), and the others with
  two digits. That is too coarse for real rays: they do not meet in a point. The first-order values
  are not affected.
