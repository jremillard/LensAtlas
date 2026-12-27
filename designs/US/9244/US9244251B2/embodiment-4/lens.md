# Miniature camera lens, 4 elements, 1.91 mm

- lens: US9244251B2/embodiment-4
- source: US9244251B2
- example: Embodiment 4, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sekonix Co., Ltd. from the patent "Wide-angle photographic lens system
enabling correction of distortion". It has 4 elements and 8 aspheric surfaces. The focal length is
1.91 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.511 | 0.5 | 1.531 / 55.8 | element 1, asphere |
| 2 | -19.875 | 0.45 | air | asphere |
| 3 | infinity | 0.23 | air | stop in the patent, stop |
| 4 | -3.97 | 0.48 | 1.531 / 55.8 | element 2, asphere |
| 5 | -1.309 | 0.05 | air | asphere |
| 6 | -1.441 | 0.9 | 1.531 / 55.8 | element 3, asphere |
| 7 | -0.701 | 0.01 | air | asphere |
| 8 | 1.51 | 0.45 | 1.6375 / 23 | element 4, asphere |
| 9 | 0.713 | 0.34 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.40899E-01 | -8.49158E-02 | 4.39782E-02 | -1.14493E-02 | 1.37244E-03 | -9.1657E-05 |
| 2 | 0 | 2.54633E-01 | -4.10011E-01 | 5.14399E-01 | -3.92954E-01 | 1.59184E-01 | -2.64859E-02 |
| 4 | 0 | -4.16636E-01 | -2.04682E-01 | -2.15252E+00 | 5.63511E+00 | -8.3796E-01 | -9.18045E-02 |
| 5 | 0 | 5.48837E-02 | 5.46518E-02 | -7.43848E-01 | 5.19333E-01 | 0 | 0 |
| 6 | 0 | 4.17881E-01 | -1.29133E-01 | 3.10844E-02 | -7.38627E-04 | 0 | 0 |
| 7 | -0.8654 | 4.15074E-01 | -6.18869E-01 | 4.91068E-01 | 7.33423E-03 | -1.33472E-01 | 3.71286E-02 |
| 8 | 0 | -2.61629E-01 | -5.27086E-02 | 6.00552E-02 | -2.05276E-02 | 0 | 0 |
| 9 | -3.9093 | -8.49719E-02 | -1.27476E-02 | 2.32269E-02 | -1.00753E-02 | 1.90186E-03 | -1.39E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.94 | mm | 0.00752 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.45 | mm | 0.0276 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.8 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.7 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element1` (calculated 34.6902). The patent means something else, or the number was misread.
