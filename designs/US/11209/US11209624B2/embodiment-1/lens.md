# Miniature camera lens, 6 elements, 3.851 mm, f/2.03

- lens: US11209624B2/embodiment-1
- source: US11209624B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.851
- f_number: 2.03
- half_field_deg: 40.03
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.851 mm at f/2.03, with a half field
of 40.03 degrees.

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
- Half field: 40.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 1.745 | 0.24 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 1.927 | 0.09 | air | 2 in the patent, asphere |
| 4 | 2.849 | 0.668 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -4 | 0.034 | air | 4 in the patent, asphere |
| 6 | 3.255 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.681 | 0.475 | air | 6 in the patent, asphere |
| 8 | 19.51 | 0.318 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 8.374 | 0.322 | air | 8 in the patent, asphere |
| 10 | -10.743 | 0.591 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.237 | 0.416 | air | 10 in the patent, asphere |
| 12 | -6.382 | 0.464 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.607 | 0.743 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2873 | -1.4761E-02 | -4.2631E-02 | -1.7055E-03 | -1.8644E-02 | -1.6794E-02 | 2.3486E-02 | -2.242E-03 |
| 3 | -2.0036 | -1.7599E-02 | -3.1723E-02 | -3.4266E-02 | -1.0768E-02 | 1.2963E-02 | 1.4504E-02 | -4.9994E-03 |
| 4 | -1.6807 | 1.0733E-05 | 9.9564E-03 | -1.2151E-02 | 6.0792E-03 | 8.1814E-03 | 2.172E-03 | -5.0915E-03 |
| 5 | -63.86 | -5.5702E-02 | 7.7575E-03 | 1.9897E-02 | -3.3934E-03 | -4.2984E-03 | -4.7149E-03 | 1.3424E-03 |
| 6 | 0 | -7.2812E-02 | 6.7385E-03 | 4.0421E-03 | -6.6977E-03 | 2.5564E-04 | 6.5738E-03 | -4.5409E-03 |
| 7 | -7.9095 | 4.6474E-02 | -8.1673E-03 | -1.9056E-02 | 1.5756E-02 | 1.0687E-02 | -1.3319E-02 | 4.5888E-03 |
| 8 | 0 | -1.4502E-01 | 6.9613E-02 | 1.0361E-02 | -2.038E-02 | -5.1238E-04 | 1.0685E-02 | -5.2532E-03 |
| 9 | 0 | -1.7279E-01 | 6.7428E-02 | -1.481E-02 | 1.0327E-03 | 2.5932E-03 | 6.1596E-04 | -8.6859E-04 |
| 10 | 0 | -6.9608E-02 | -4.9188E-03 | 3.4272E-03 | 8.1601E-05 | 6.2824E-05 | 2.0309E-05 | -6.6594E-05 |
| 11 | -3.3694 | -3.9752E-02 | 1.4145E-02 | -5.7085E-04 | -2.5728E-04 | -9.3797E-06 | 2.5598E-06 | 1.6146E-06 |
| 12 | 0 | -1.7836E-02 | 2.8148E-03 | 2.0709E-04 | -2.7908E-06 | -3.5802E-06 | -7.4989E-07 | 1.0021E-07 |
| 13 | -8.3442 | -3.1E-02 | 5.2094E-03 | -6.428E-04 | 1.709E-05 | 1.8438E-06 | -9.1127E-08 | 2.3858E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.851 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.03 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
