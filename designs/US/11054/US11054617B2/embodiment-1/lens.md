# Miniature camera lens, 6 elements, 3.853 mm, f/1.73

- lens: US11054617B2/embodiment-1
- source: US11054617B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.853
- f_number: 1.73
- half_field_deg: 36.53
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Imaging optical lens
having lenses of +−−−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.853 mm at f/1.73, with a half field of 36.53 degrees.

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
- Half field: 36.5295 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.497 | air | stop in the patent, stop |
| 2 | 1.505 | 0.785 | 1.5286 / 76.98 | 1 in the patent, element 1, asphere |
| 3 | 4.949 | 0.09 | air | 2 in the patent, asphere |
| 4 | 4.373 | 0.229 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 3.205 | 0.304 | air | 4 in the patent, asphere |
| 6 | -52.054 | 0.427 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -73.144 | 0.112 | air | 6 in the patent, asphere |
| 8 | 241.292 | 0.293 | 1.615 / 25.92 | 7 in the patent, element 4, asphere |
| 9 | 9.737 | 0.191 | air | 8 in the patent, asphere |
| 10 | 4.957 | 0.748 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.487 | 0.168 | air | 10 in the patent, asphere |
| 12 | -5.498 | 0.345 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.25 | 0.562 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.284 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.246 | -2.72E-03 | 9.44E-02 | -2.65E-01 | 4.62E-01 | -4.49E-01 | 2.31E-01 | -4.84E-02 |
| 3 | 15 | -4.17E-02 | -9.72E-02 | 3.84E-01 | -6.71E-01 | 6.28E-01 | -3.03E-01 | 5.43E-02 |
| 4 | 9.27 | -1.32E-01 | 5.96E-02 | 9.77E-02 | -2.41E-01 | 2.73E-01 | -1.63E-01 | 3.86E-02 |
| 5 | 9.1 | -1.31E-01 | 1.47E-01 | -4.4E-01 | 1.18E+00 | -1.85E+00 | 1.48E+00 | -4.8E-01 |
| 6 | 177 | -1.35E-01 | 1.56E-01 | -7.67E-01 | 1.65E+00 | -2.05E+00 | 1.3E+00 | -3.1E-01 |
| 7 | -500 | -1.63E-01 | -1.28E-01 | 9.53E-01 | -2.79E+00 | 3.82E+00 | -2.55E+00 | 6.73E-01 |
| 8 | -498 | -2.39E-01 | -4.92E-03 | 7.03E-01 | -1.79E+00 | 2.02E+00 | -1.1E+00 | 2.26E-01 |
| 9 | 2.22 | -2.55E-01 | 1.63E-01 | -8.35E-02 | 2.99E-02 | 1.25E-02 | -1.37E-02 | 2.87E-03 |
| 10 | -32.6 | 1.55E-02 | -8.62E-02 | 5.38E-02 | -3.28E-02 | 1.16E-02 | -1.89E-03 | 1.35E-04 |
| 11 | -9.28 | 9.8E-02 | -4.16E-02 | -6.15E-03 | 6.34E-03 | -1.41E-03 | 1.15E-04 | -1.97E-06 |
| 12 | -0.848 | -1.51E-01 | 8.76E-02 | -2.6E-02 | 6.5E-03 | -1.39E-03 | 1.87E-04 | -1.1E-05 |
| 13 | -9.8 | -1.23E-01 | 6.77E-02 | -2.8E-02 | 7.29E-03 | -1.14E-03 | 1.02E-04 | -4.04E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.853 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.781 | mm | 0.0302 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.462 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -332.539 | mm | 2.66 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.356 | mm | 0.131 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.181 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.861 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces.
- **Doubtful value** `f_element2` (calculated -19.6786): printed -19.462, table gives -19.679 (about
  1% apart; weak element, rounded data).
- **Doubtful value** `f_element4` (calculated -16.5062): printed -16.356, table gives -16.506 (about
  1% apart; weak element, rounded data).
