# Miniature camera lens, 6 elements, 3.301 mm, f/2.19

- lens: US11460663B2/embodiment-2
- source: US11460663B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.301
- f_number: 2.19
- half_field_deg: 44.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.301 mm at f/2.19, with a half field
of 44.28 degrees.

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
- Half field: 44.285 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.075 | air | stop in the patent, stop |
| 2 | 2.644 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.614 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.908 | 0.403 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 8.043 | 0.202 | air | 4 in the patent, asphere |
| 6 | -6.776 | 0.222 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -6.346 | 0.311 | air | 6 in the patent, asphere |
| 8 | -2.675 | 0.419 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.842 | 0.16 | air | 8 in the patent, asphere |
| 10 | -0.806 | 0.287 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.242 | 0.04 | air | 10 in the patent, asphere |
| 12 | 1.159 | 0.891 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.224 | 1.003 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.5867 | -1.992E-02 | 1.1822E-01 | 2.3123E-01 | -1.1159E+00 | -1.1912E+00 | 6.7738E+00 | -5.7463E+00 |
| 3 | 20.341 | 2.2934E-01 | 1.3327E-01 | -1.1865E+00 | -4.7795E-01 | 2.0237E+00 | 5.6817E+00 | -1.3517E+01 |
| 4 | 4.7461 | 1.8991E-01 | -2.3878E-01 | -9.1108E-01 | -1.8917E-01 | 1.9827E+00 | 2.3682E+00 | -1.3201E+01 |
| 5 | -13.304 | -1.1963E-01 | -2.778E-01 | 2.1891E-02 | 2.276E-01 | -4.6838E-01 | -3.5899E+00 | 5.6358E+00 |
| 6 | 22.909 | -1.6091E-01 | -1.0446E-01 | -8.2674E-03 | 3.0635E-01 | 7.7258E-01 | 1.8825E+00 | -2.4966E+00 |
| 7 | 16.304 | -5.4134E-02 | -5.1405E-02 | 2.2049E-01 | 2.5303E-01 | -2.7651E-01 | 3.6196E-01 | 4.4795E-01 |
| 8 | -4.5927 | -1.318E-01 | 6.3361E-02 | -3.1459E-02 | -4.2879E-02 | 3.7995E-02 | 1.3293E-01 | -2.369E-01 |
| 9 | 1.3567 | -8.9978E-02 | 6.9474E-02 | 1.8392E-02 | -6.3342E-03 | -9.2374E-04 | -5.3016E-03 | -2.3357E-03 |
| 10 | -5.6867 | -7.5405E-02 | -3.0611E-02 | -1.9833E-03 | -3.1195E-03 | -1.2979E-02 | -7.5322E-03 | -3.2569E-03 |
| 11 | -4.9611 | 1.3749E-02 | -2.8587E-02 | -1.6936E-03 | 1.1117E-03 | 7.5014E-04 | 3.0763E-04 | -1.7935E-06 |
| 12 | -8.5466 | -7.4321E-02 | 1.1177E-02 | 1.3784E-04 | -4.6137E-05 | -5.1999E-06 | -2.0217E-06 | 3.3464E-07 |
| 13 | -4.965 | -4.2561E-02 | 7.3794E-03 | -1.0211E-03 | 5.1462E-05 | -1.5917E-07 | -5.2237E-08 | 9.4208E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.301 | mm | 0.0132 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.285 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
