# Miniature camera lens, 6 elements, 6.781 mm, f/2.46

- lens: US9804364B2/example-5
- source: US9804364B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.781
- f_number: 2.46
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 6.781 mm at f/2.46, with a half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -248.941 | 1.481 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -23.657 | 0.37 | air | asphere |
| 3 | infinity | 0.055 | air | stop |
| 4 | 7.471 | 1.113 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -4.713 | 0.04 | air | asphere |
| 6 | 6.329 | 0.606 | 1.6142 / 25.58 | element 3, asphere |
| 7 | 3 | 1.12 | air | asphere |
| 8 | -8.108 | 0.7 | 1.6142 / 25.58 | element 4, asphere |
| 9 | 17.701 | 0.195 | air | asphere |
| 10 | -35 | 1.772 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.915 | 0.902 | air | asphere |
| 12 | 32.003 | 0.95 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.3 | 1.3 | air | asphere |
| 14 | infinity | 0.3 | 1.567 / 37.8 |  |
| 15 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.392E-03 | 3.309E-05 | 7.116E-06 | 0 | 0 | 0 | 0 |
| 2 | 0 | 1.717E-03 | -4.359E-04 | 1.704E-04 | 0 | 0 | 0 | 0 |
| 4 | 1.011 | 7.227E-03 | -1.705E-03 | 4.264E-04 | -1.233E-04 | 0 | 0 | 0 |
| 5 | 3.907 | 1.836E-02 | -7.84E-03 | 1.822E-03 | -1.749E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.569E-02 | -5.368E-04 | -1.383E-03 | 4.016E-04 | -3.957E-05 | 0 | 0 |
| 7 | -4.98 | -9.296E-03 | 4.46E-03 | -2.35E-03 | 4.838E-04 | -4.444E-05 | 0 | 0 |
| 8 | 0 | -2.432E-02 | -9.833E-05 | 1.089E-03 | -1.292E-04 | -1.395E-06 | 0 | 0 |
| 9 | 0 | -1.763E-02 | 2.12E-04 | 9.477E-06 | -1.3E-05 | 3.858E-06 | 0 | 0 |
| 10 | 0 | 9.31E-04 | -7.926E-04 | -1.93E-04 | 6.489E-05 | -4.362E-06 | 0 | 0 |
| 11 | -2.93 | -1.661E-02 | 3.287E-03 | -5.536E-04 | 8.704E-05 | -5.056E-06 | -8.9E-08 | 1.121E-08 |
| 12 | 0 | -1.048E-02 | 7.338E-04 | -1.602E-05 | 1.182E-07 | -3.665E-08 | 2.222E-09 | -3.549E-11 |
| 13 | -5.11 | -9.167E-03 | 9.661E-04 | -7.557E-05 | 3.561E-06 | -9.042E-08 | 9.343E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.781 | mm | 0.0271 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.3 deg | 5.98 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
